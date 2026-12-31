# bluenoiseoptimal

Blue Noise through Optimal Transport. Le dépôt contient les versions originales et les variantes modernisées `_new`, adaptées à CMake, Qt6, CGAL et SuiteSparse récents.

## Outils

- **`bbnot_new`** : domaine borné avec densité constante, pour les tests, le profilage et les mesures de temps.
- **`ibnot_new`** : domaine borné avec densité variable, pour le tramage d’images.
- **`pbnot_new`** : domaine périodique avec densité constante, pour les analyses spectrales et spatiales.

## Compilation sous Windows avec MSYS2 UCRT64

Les variantes `_new` nécessitent CMake 3.22 ou supérieur, un compilateur C/C++17, Qt6, CGAL et SuiteSparse.

### 1. Installer les dépendances

Ouvrir un terminal **MSYS2 UCRT64**, puis installer les packages :

```bash
pacman -S --needed base-devel \
  mingw-w64-ucrt-x86_64-toolchain \
  mingw-w64-ucrt-x86_64-cmake \
  mingw-w64-ucrt-x86_64-ninja \
  mingw-w64-ucrt-x86_64-qt6-base \
  mingw-w64-ucrt-x86_64-qt6-tools \
  mingw-w64-ucrt-x86_64-cgal \
  mingw-w64-ucrt-x86_64-suitesparse
```

Pour `ibnot_new`, installer également le support des formats d’images PNG/JPEG :

```bash
pacman -S --needed mingw-w64-ucrt-x86_64-qt6-imageformats
```

### 2. Compiler les trois outils

Exécuter les commandes suivantes depuis la racine du dépôt.

#### `bbnot_new`

```bash
cmake -S bnot-src/bbnot_new -B build-bbnot-new -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build build-bbnot-new
```

#### `ibnot_new`

```bash
cmake -S bnot-src/ibnot_new -B build-ibnot-new -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build build-ibnot-new
```

#### `pbnot_new`

```bash
cmake -S bnot-src/pbnot_new -B build-pbnot-new -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build build-pbnot-new
```

Les exécutables sont générés dans les dossiers `build-bbnot-new`, `build-ibnot-new` et `build-pbnot-new`.
