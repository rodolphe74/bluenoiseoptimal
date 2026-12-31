# dat2png

`dat2png` convertit un fichier DAT de points 2D en image PNG avec des points noirs sur fond blanc. Il utilise uniquement la bibliothèque standard de Python 3.

## Usage

```bash
python3 dat2png.py input.dat output.png
python3 dat2png.py input.dat output.png --size 5
python3 dat2png.py input.dat output.png --size 8 --width 2048 --height 2048
```

- `--size`, ou `-s` : diamètre des points en pixels, par défaut `3`.
- `--width` et `--height` : dimensions de l’image, par défaut `1024 × 1024`.
- `--margin` : marge fractionnaire de chaque côté, par défaut `0.05`.

Les coordonnées sont ajustées à l’image en conservant les proportions. L’axe Y est inversé pour correspondre à l’orientation des images.

## Format DAT

Une coordonnée `x y` par ligne. Une première ligne contenant uniquement le nombre de points est acceptée. Les commentaires commencent par `#`. Les parenthèses et les virgules sont également acceptées.

```text
# exemple
3
-1.0 -1.0
0.0 0.0
1.0 1.0
```
