# bluenoiseoptimal
[Blue Noise through Optimal Transport](https://www.geometry.caltech.edu/BlueNoise/).

<img src="samples/staring.png" alt="Exemple" width="100%">

Le dépôt contient les versions originales et les variantes modernisées `_new`, adaptées à CMake, Qt6, CGAL et SuiteSparse récents.

## Outils

- **`bbnot_new`** : domaine borné avec densité constante, pour les tests, le profilage et les mesures de temps.
- **`ibnot_new`** : domaine borné avec densité variable, pour le tramage d’images.
- **`pbnot_new`** : domaine périodique avec densité constante, pour les analyses spectrales et spatiales.

## Conversion Python : `dat2png`

Le programme **`dat2png`** (`bnot-src/dat2png/dat2png.py`) convertit un fichier `.dat` contenant des coordonnées 2D en une image PNG avec des points noirs sur fond blanc. Il utilise uniquement la bibliothèque standard de Python 3.

```bash
python3 bnot-src/dat2png/dat2png.py points.dat trame.png --size 5
```

L’option `--size` règle la taille des points ; `--width`, `--height` et `--margin` permettent de configurer l’image. Voir [la documentation de dat2png](bnot-src/dat2png/README.md) pour toutes les options.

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

## Compilation sous macOS avec Homebrew

Sur macOS, installer les Command Line Tools Xcode si nécessaire, puis les packages Homebrew :

```bash
xcode-select --install
brew install cmake ninja qt@6 cgal suitesparse libomp
```

`libomp` est nécessaire avec Apple Clang pour la dépendance OpenMP de SuiteSparse. Configurer CMake pour trouver Qt6 et les packages Homebrew :

```bash
export CMAKE_PREFIX_PATH="$(brew --prefix):$(brew --prefix qt@6)${CMAKE_PREFIX_PATH:+:$CMAKE_PREFIX_PATH}"
LIBOMP="$(brew --prefix libomp)"
```

Les commandes suivantes compilent les trois variantes avec Ninja. Les dossiers `-mac` évitent de réutiliser un cache CMake créé dans un autre environnement :

```bash
for tool in bbnot ibnot pbnot; do
  cmake -S "bnot-src/${tool}_new" -B "build-${tool}-new-mac" -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DOpenMP_C_FLAGS="-Xpreprocessor -fopenmp -I$LIBOMP/include" \
    -DOpenMP_C_LIB_NAMES="omp" \
    -DOpenMP_omp_LIBRARY="$LIBOMP/lib/libomp.dylib" \
    -DOpenMP_C_INCLUDE_DIR="$LIBOMP/include" \
    -DOpenMP_CXX_FLAGS="-Xpreprocessor -fopenmp -I$LIBOMP/include" \
    -DOpenMP_CXX_LIB_NAMES="omp" \
    -DOpenMP_CXX_INCLUDE_DIR="$LIBOMP/include" || break

  cmake --build "build-${tool}-new-mac" || break
done
```

Les exécutables sont générés dans `build-bbnot-new-mac`, `build-ibnot-new-mac` et `build-pbnot-new-mac`.
