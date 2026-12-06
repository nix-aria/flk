{
    description = "Nix flake helper";
    inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

    outputs = { self, nixpkgs, ... }: let
        systems = nixpkgs.lib.systems.flakeExposed;
        forAllSystems = nixpkgs.lib.genAttrs systems;
    in {
        packages = forAllSystems (system: let
            pkgs = nixpkgs.legacyPackages.${system};
            python = pkgs.python315.withPackages (ps: []);
        in rec {
            flk = pkgs.stdenvNoCC.mkDerivation {
                pname = "flk";
                version = "0.1.0";
                src = ./flk;

                nativeBuildInputs = [ pkgs.makeWrapper ];

                dontBuild = true;

                installPhase = ''
                    runHook preInstall

                    mkdir -p $out/bin $out/lib/flk
                    cp -r . $out/lib/flk/

                    makeWrapper ${python}/bin/python $out/bin/flk \
                        --prefix PYTHONPATH : "$out/lib" \
                        --add-flags "-P -c 'from flk import main; main()'" \
                        --prefix PATH : ${pkgs.lib.makeBinPath [ pkgs.rom pkgs.git ]}

                    runHook postInstall
                '';

                meta.mainProgram = "flk";
            };

            default = flk;
        });

        devShells = forAllSystems (system: let
            pkgs = nixpkgs.legacyPackages.${system};
        in {
            default = pkgs.mkShell {
                packages = [
                    self.packages.${system}.flk
                    pkgs.python315
                ];
            };
        });
    };
}
