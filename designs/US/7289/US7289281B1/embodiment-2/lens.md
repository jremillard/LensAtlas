# Zoom projection lens, 14 elements, 19.43 to 32.07 mm, f/1.75 to 2.64

- lens: US7289281B1/embodiment-2
- source: US7289281B1
- example: Numerical embodiment 2 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 19.43 to 32.07
- f_number: 1.75 to 2.64
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 14 elements and 4 aspheric surfaces. The focal length is 19.43 to 32.07 mm at f/1.75 to 2.64.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | d8 | d11 | d13 | d15 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 19.43 | 1760 | 1.75 | 20.5 | 2.5 | 32.34 | 7.37 | 0.6 | 11.80008 |
| 2 | 32.07 | 1760 | 2.64 | 1.28 | 0.7 | 10.15 | 30.93 | 20.25 | 11.79528 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.37 | 2.8 | 1.51633 / 64.1 | element 1 |
| 2 | 26.56 | 7.4 | air |  |
| 3 | 120.94 | 4 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 29.91 | 15.16 | air | asphere |
| 5 | -31.02 | 1.9 | 1.48749 / 70.2 | element 3 |
| 6 | 157.67 | 2.8 | air |  |
| 7 | -119.73 | 3.92 | 1.68893 / 31.1 | element 4 |
| 8 | -49.04 | d8 | air |  |
| 9 | 186.25 | 7.5 | 1.834 / 37.2 | element 5 |
| 10 | -43.03 | 2.1 | 1.80518 / 25.4 | element 6 |
| 11 | -168.59 | d11 | air |  |
| 12 | 45.01 | 4.65 | 1.60342 / 38 | element 7 |
| 13 | 290.13 | d13 | air |  |
| 14 | 64.36 | 2.63 | 1.49699 / 81.5 | element 8 |
| 15 | -487.26 | d15 | air |  |
| 16 | -80.3 | 3.34 | 1.48749 / 70.2 | element 9 |
| 17 | -20.09 | 1.2 | 1.80518 / 25.4 | element 10 |
| 18 | 22.38 | 5.72 | 1.48749 / 70.2 | element 11 |
| 19 | -60.02 | 4.09 | air |  |
| 20 | -1000 | 3 | 1.52996 / 55.8 | element 12, asphere |
| 21 | -979.34 | 0.15 | air | asphere |
| 22 | -884.68 | 7.3 | 1.68893 / 31.1 | element 13 |
| 23 | -31.5 | d23 | air |  |
| 24 | 278 | 3.8 | 1.80518 / 25.4 | element 14 |
| 25 | -96.79 | 2 | air |  |
| 26 | infinity | 31.34 | 1.51633 / 64.1 | glass block or cover glass |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.084E-05 | -4.667E-08 | 1.052E-10 | -1.207E-13 | 8.556E-17 |
| 4 | 0 | 1.627E-05 | -5.403E-08 | 1.085E-10 | -1.095E-13 | 1.462E-16 |
| 20 | 0 | -3.638E-05 | -1.04E-08 | 2.92E-10 | -1.776E-12 | 3.593E-15 |
| 21 | 0 | -3.099E-05 | 8.851E-09 | 1.54E-11 | -1.845E-13 | 3.928E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.43 | mm | 0.0777 | printed | Numerical embodiment 2 in text.md |
| f_2 | focal length | position 2 | 32.07 | mm | 0.128 | printed | Numerical embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is not given.
- The object distance is the one of the row "Screen" in the table.
- Surface 13 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
