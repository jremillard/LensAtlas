# Zoom projection lens with a long back focus, F/2.1

- lens: US6449101B1/lens-y
- source: US6449101B1
- example: Table 3, lens Y, in text.md
- type: zoom projection lens
- elements: 14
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
| 1 | 2000 | 7.55 | 13.89 | 4.32 |
| 2 | 2000 | 41.01 | 4.93 | 8.63 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.36 | 10.13 | 1.729 / 54.7 |  |
| 2 | 452.01 | 0 | air |  |
| 3 | 63.34 | 3.77 | 1.804 / 39.6 |  |
| 4 | 32.23 | 9.61 | air |  |
| 5 | 3836.59 | 2.1 | 1.729 / 54.7 |  |
| 6 | 36.72 | d6 | air |  |
| 7 | -226.55 | 5.5 | 1.816 / 46.6 |  |
| 8 | -56.39 | 0 | air |  |
| 9 | -204.82 | 2.1 | 1.606 / 43.7 |  |
| 10 | 37.76 | d10 | air |  |
| 11 | 162.5 | 2.1 | 1.532 / 48.9 |  |
| 12 | 30.22 | 0.82 | air |  |
| 13 | 34.2 | 9.59 | 1.75 / 35.3 |  |
| 14 | -86.49 | 3.59 | air |  |
| 15 | -31.03 | 10 | 1.439 / 95 |  |
| 16 | -52.75 | d16 | air |  |
| 17 | -74.88 | 9.38 | 1.487 / 70.2 |  |
| 18 | -34.99 | 39.15 | air |  |
| 19 | 219.55 | 7.36 | 1.487 / 70.2 |  |
| 20 | -30.17 | 0 | air |  |
| 21 | -30.17 | 2.1 | 1.835 / 42.7 |  |
| 22 | 60.55 | 0 | air |  |
| 23 | 60.55 | 7.87 | 1.487 / 70.2 |  |
| 24 | -54.71 | 0 | air |  |
| 25 | 110.22 | 8.23 | 1.487 / 70.2 |  |
| 26 | -46.7 | 5.28 | air |  |
| 27 | 56.93 | 10 | 1.487 / 70.2 |  |
| 28 | 302.99 | 40.55441 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_shift | image distance in position 1 less that in position 2 |  | 2.83 | mm | 0.2 | printed | Table 3, last line |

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
- The last space is printed as 4.46 and 1.63. Here the last thickness is the image distance without
  the prism.
- The table was read by an AI from the text of the patent and traced before it was taken.
