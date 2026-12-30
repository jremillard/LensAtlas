# Zoom projection lens, 11 elements, 16.68 to 24.7 mm, f/2.2 to 2.73

- lens: US7433130B2/embodiment-2
- source: US7433130B2
- example: Numerical Embodiment 2 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 16.68 to 24.7
- f_number: 2.2 to 2.73
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 11 elements and 2 aspheric surfaces. The focal length is 16.68 to 24.7 mm at f/2.2 to 2.73.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | d6 | d8 | d11 | d14 | d19 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.68 | 2100 | 2.2 | 41.37 | 21.63 | 13.38 | 2.27 | 0.74 | 12.69413 |
| 2 | 24.7 | 2100 | 2.73 | 12.69 | 22.91 | 18.18 | 3.34 | 22.28 | 12.68382 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.87 | 1.6 | 1.744 / 44.8 | element 1 |
| 2 | 16 | 9.23 | air |  |
| 3 | -67.74 | 2.5 | 1.58313 / 59.4 | element 2, asphere |
| 4 | 26.29 | 16.7 | air | asphere |
| 5 | 338.39 | 4.93 | 1.62588 / 35.7 | element 3 |
| 6 | -51.79 | d6 | air |  |
| 7 | 57.72 | 3.88 | 1.48749 / 70.2 | element 4 |
| 8 | -221.38 | d8 | air |  |
| 9 | 29.44 | 2.56 | 1.60342 / 38 | element 5 |
| 10 | 58.34 | 2.72 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 405.52 | 1 | 1.834 / 37.2 | element 6 |
| 13 | 16.59 | 5.56 | 1.48749 / 70.2 | element 7 |
| 14 | -28.18 | d14 | air |  |
| 15 | -18.22 | 1.1 | 1.834 / 37.2 | element 8 |
| 16 | 40.47 | 4.47 | 1.48749 / 70.2 | element 9 |
| 17 | -36.32 | 0.15 | air |  |
| 18 | 86.52 | 7.62 | 1.48749 / 70.2 | element 10 |
| 19 | -21.6 | d19 | air |  |
| 20 | 141.41 | 2.59 | 1.80518 / 25.4 | element 11 |
| 21 | -117.7 | 2.2 | air |  |
| 22 | infinity | 27.24 | 1.51633 / 64.1 | glass block or cover glass |
| 23 | infinity | 18 | 1.80518 / 25.4 | glass block or cover glass |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.8653 | 5.386E-06 | -1.11E-07 | 1.003E-09 | -5.566E-12 | 1.157E-14 |
| 4 | -4.329 | 5.179E-06 | -1.528E-07 | 9.511E-10 | -4.889E-12 | 9.829E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.68 | mm | 0.0667 | printed | Numerical Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 24.7 | mm | 0.0988 | printed | Numerical Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is not given.
- The object distance is the one of the row "Screen" in the table.
- Surface 4, A6: the patent prints -1.528E-03, used is -1.528E-07. With the printed value no ray
  comes to a focus; with the corrected one they are sharp, and the other embodiments have terms of
  this size.
- The table was read by an AI from the text of the patent and traced before it was taken.
