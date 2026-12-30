# Zoom projection lens with a long back focus, F/2.1

- lens: US6449101B1/lens-x
- source: US6449101B1
- example: Table 2, lens X, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d10 | d16 |
|---|---|---|---|---|
| 1 | 2000 | 7 | 11.43 | 11.3 |
| 2 | 2000 | 39.34 | 4.95 | 17.66 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.64 | 8.67 | 1.729 / 54.7 |  |
| 2 | 542.47 | 0 | air |  |
| 3 | 75.38 | 5.84 | 1.804 / 39.6 |  |
| 4 | 34.38 | 8.67 | air |  |
| 5 | 525.1 | 2.1 | 1.729 / 54.7 |  |
| 6 | 35.98 | d6 | air |  |
| 7 | -8984.87 | 6.37 | 1.816 / 46.6 |  |
| 8 | -74.15 | 5.71 | air |  |
| 9 | -200.69 | 2.1 | 1.606 / 43.7 |  |
| 10 | 33.65 | d10 | air |  |
| 11 | 164.41 | 2.1 | 1.532 / 48.9 |  |
| 12 | 54.68 | 1.81 | air |  |
| 13 | 102.23 | 8.55 | 1.75 / 35.3 |  |
| 14 | -60.44 | 0.65 | air |  |
| 15 | -51.73 | 10 | 1.439 / 95 |  |
| 16 | -137.82 | d16 | air |  |
| 17 | -145.07 | 10 | 1.487 / 70.2 |  |
| 18 | -37.62 | 63.14 | air |  |
| 19 | 60.01 | 8.68 | 1.487 / 70.2 |  |
| 20 | -59.93 | 0 | air |  |
| 21 | -59.93 | 2.1 | 1.835 / 42.7 |  |
| 22 | 36 | 0 | air |  |
| 23 | 36 | 10.45 | 1.487 / 70.2 |  |
| 24 | -80.02 | 0 | air |  |
| 25 | 59.82 | 10.04 | 1.487 / 70.2 |  |
| 26 | -57.29 | 51.47138 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 26 | -1.6967 | 2.60377E-07 | -1.28585E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_shift | image distance in position 1 less that in position 2 |  | 5.05 | mm | 0.2 | printed | Table 2, last line |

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
- The last space is printed as 8.09 and 3.04. Here the last thickness is the image distance without
  the prism.
- The two aspheric numbers A and B are taken as the fourth and sixth order; the text gives no
  formula with them.
- The table was read by an AI from the text of the patent and traced before it was taken.
