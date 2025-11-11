{ pkgs ? import <nixpkgs> {} }:

let
  libs = [
    pkgs.gcc.cc.lib
    pkgs.xorg.libX11       # 'Failed to load Xlib' hatası için
    pkgs.xorg.libXrandr
    pkgs.xorg.libXinerama
    pkgs.xorg.libXcursor
    pkgs.xorg.libXi
    pkgs.xorg.libXfixes

    # 2. OpenGL Kütüphanesi (Grafik çizimi için - rlgl modülü)
    pkgs.libGL

    # 3. Ses Kütüphanesi (Ses çalmak için - raudio modülü)
    pkgs.alsa-lib
  ];
in
pkgs.mkShell {
  buildInputs = [
    pkgs.uv
    pkgs.python312
    
  ] ++ libs;

  shellHook = ''
    for lib in ${pkgs.lib.concatStringsSep " " (map (p: "${p}/lib") libs)};
    do
      export LD_LIBRARY_PATH="$lib:$LD_LIBRARY_PATH"
    done

    echo "export LD_LIBRARY_PATH=$LD_LIBRARY_PATH" >> .venv/bin/activate
    echo "export QT_QPA_PLATFORM_PLUGIN_PATH=$QT_QPA_PLATFORM_PLUGIN_PATH" >> .venv/bin/activate
  '';
}
