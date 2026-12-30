# Zoom projection lens with a long back focus, F/2.1

- lens: US6449101B1/lens-z
- source: US6449101B1
- example: Table 4, lens Z, in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- f_number: 2.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for projectors with a large glass block between lens and panel. The table runs from the
screen to the panel. By Acer Communications and Multimedia (BenQ).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d10 | d16 |
|---|---|---|---|---|
| 1 | 2000 | 11.1 | 12.72 | 9.79 |
| 2 | 2000 | 45.6 | 7.13 | 16.78 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.82 | 9.8 | 1.729 / 54.7 |  |
| 2 | 357.96 | 3.97 | air |  |
| 3 | 99.12 | 3 | 1.804 / 39.6 |  |
| 4 | 34.69 | 7.49 | air |  |
| 5 | 248.24 | 2.1 | 1.729 / 54.7 |  |
| 6 | 36.32 | d6 | air |  |
| 7 | -419.35 | 5.94 | 1.816 / 46.6 |  |
| 8 | -67 | 11.68 | air |  |
| 9 | -179.81 | 2.1 | 1.606 / 43.7 |  |
| 10 | 30.91 | d10 | air |  |
| 11 | 155.47 | 2.1 | 1.532 / 48.9 |  |
| 12 | 58.75 | 1.46 | air |  |
| 13 | 114.16 | 7.97 | 1.75 / 35.3 |  |
| 14 | -53.95 | 0.76 | air |  |
| 15 | -44.83 | 5 | 1.439 / 95 |  |
| 16 | -102.68 | d16 | air |  |
| 17 | -110.98 | 9.5 | 1.487 / 70.2 |  |
| 18 | -34.88 | 62 | air |  |
| 19 | 153.82 | 10 | 1.487 / 70.2 |  |
| 20 | -41.91 | 0 | air |  |
| 21 | -52.68 | 5.23 | 1.487 / 70.2 |  |
| 22 | -33.89 | 0 | air |  |
| 23 | -33.89 | 2.1 | 1.835 / 42.7 |  |
| 24 | 66.61 | 0 | air |  |
| 25 | 66.61 | 9.27 | 1.487 / 70.2 |  |
| 26 | -69.05 | 0 | air |  |
| 27 | 101.57 | 7.66 | 1.487 / 70.2 |  |
| 28 | -76.09 | 0.66 | air |  |
| 29 | 81.54 | 5.62 | 1.487 / 70.2 |  |
| 30 | 1589.12 | 51.55164 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_shift | image distance in position 1 less that in position 2 |  | 4.83 | mm | 0.2 | printed | Table 4, last line |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints a focal length of 80 mm for all four lenses. The tables give 26.0 to 20.6 mm for
  all four, so the 80 must be something else or wrong. It is not used here.
- What the table proves by itself: the last space, to the flat face of a prism that is not printed,
  changes just as much between the two positions as the calculated image distance does.
- The table prints the index 1.835 / 42.7 in the line of surface 22, a space of zero, and 1.487 for
  the thin negative lens at surface 23. The 1.835 belongs to the negative lens: a lens made of three
  pieces of the same glass would not make sense, and only so the image distance changes as printed.
- The last space is printed as 6.86 and 2.03. Here the last thickness is the image distance without
  the prism.
- The table was read by an AI from the text of the patent and traced before it was taken.
