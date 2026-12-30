# Zoom projection lens with a long back focus, F/2.1

- lens: US6449101B1/lens-w
- source: US6449101B1
- example: Table 1, lens W, in text.md
- type: zoom projection lens
- elements: 13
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
| 1 | 2000 | 7 | 11 | 12.65 |
| 2 | 2000 | 39.17 | 5.03 | 17.25 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.54 | 10.07 | 1.729 / 54.7 |  |
| 2 | 681.41 | 0 | air |  |
| 3 | 72.09 | 3.18 | 1.804 / 39.6 |  |
| 4 | 34.67 | 8.54 | air |  |
| 5 | 331.57 | 2.1 | 1.729 / 54.7 |  |
| 6 | 32.26 | d6 | air |  |
| 7 | -8849.16 | 6.41 | 1.816 / 46.6 |  |
| 8 | -67.01 | 3.29 | air |  |
| 9 | -316.34 | 2.1 | 1.606 / 43.7 |  |
| 10 | 30.82 | d10 | air |  |
| 11 | 183.78 | 2.1 | 1.532 / 48.9 |  |
| 12 | 40.09 | 1.42 | air |  |
| 13 | 55.75 | 8.64 | 1.75 / 35.3 |  |
| 14 | -78.09 | 1.37 | air |  |
| 15 | -55.1 | 10 | 1.439 / 95 |  |
| 16 | -122.71 | d16 | air |  |
| 17 | -113.4 | 10 | 1.487 / 70.2 |  |
| 18 | -35.2 | 57.14 | air |  |
| 19 | 75.84 | 9.33 | 1.487 / 70.2 |  |
| 20 | -48.81 | 0 | air |  |
| 21 | -48.81 | 2.1 | 1.835 / 42.7 |  |
| 22 | 41.65 | 0 | air |  |
| 23 | 41.65 | 10.07 | 1.487 / 70.2 |  |
| 24 | -51.48 | 0 | air |  |
| 25 | 45.9 | 10 | 1.487 / 70.2 |  |
| 26 | -103.46 | 47.78117 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_shift | image distance in position 1 less that in position 2 |  | 4.85 | mm | 0.2 | printed | Table 1, last line |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints a focal length of 80 mm for all four lenses. The tables give 26.0 to 20.6 mm for
  all four, so the 80 must be something else or wrong. It is not used here.
- What the table proves by itself: the last space, to the flat face of a prism that is not printed,
  changes just as much between the two positions as the calculated image distance does.
- The table prints the index 1.835 / 42.7 in the line of surface 22, a space of zero, and 1.487 for
  the thin negative lens at surface 21. The 1.835 belongs to the negative lens: a lens made of three
  pieces of the same glass would not make sense, and only so the image distance changes as printed.
- The last space is printed as 6.2 and 1.35. Here the last thickness is the image distance without
  the prism.
- The table was read by an AI from the text of the patent and traced before it was taken.
