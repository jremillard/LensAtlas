# Zoom projection lens, 14 elements, 30.3 to 48.7 mm, f/2 to 2.04

- lens: US7826147B2/embodiment-3
- source: US7826147B2
- example: Table 3 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 30.3 to 48.7
- f_number: 2 to 2.04
- half_field_deg: 23.4 to 15.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 14 elements and 2 aspheric surfaces. The focal length is 30.3 to 48.7 mm at f/2 to 2.04, with
a half field of 23.4 degrees at the wide end. The last block of glass stands for the prism and the
cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d10 | d12 | d16 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 30.3 | 3000 | 2 | 23.4 | 50.57 | 10.436 | 23.816 | 12.321 | 10.167 |
| 2 | 39.512 | 3000 | not given | not given | 19.837 | 33.035 | 16.487 | 20.286 | 10.167 |
| 3 | 48.7 | 3000 | 2.04 | 15.1 | 0.5 | 57.468 | 7.036 | 28.593 | 10.167 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.60994 | 5 | 1.84666 / 23.78 | element 1 |
| 2 | 24.37065 | 9.247 | air |  |
| 3 | 37.83295 | 5 | 1.84666 / 23.78 | element 2 |
| 4 | 28.77573 | 6.287 | air |  |
| 5 | 135.74126 | 3.2 | 1.52996 / 55.8 | element 3, asphere |
| 6 | 39.06482 | 11.477 | air | asphere |
| 7 | -25.74861 | 5 | 1.7725 / 49.6 | element 4 |
| 8 | -34.67766 | 0.5 | air |  |
| 9 | 1065.50402 | 6.515 | 1.834 / 37.16 | element 5 |
| 10 | -70.81837 | d10 | air |  |
| 11 | 83.46965 | 5.722 | 1.804 / 46.57 | element 6 |
| 12 | -34832.4803 | d12 | air |  |
| 13 | -91.54637 | 2 | 1.762 / 40.1 | element 7 |
| 14 | 33.88902 | 6.098 | 1.84666 / 23.78 | element 8 |
| 15 | -284.01886 | 1.971 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -260.04137 | 2 | 1.7847 / 26.29 | element 9 |
| 18 | 34.486 | 9.321 | 1.48749 / 70.24 | element 10 |
| 19 | -30.98326 | 1.098 | air |  |
| 20 | -27.3642 | 2 | 1.6668 / 33.05 | element 11 |
| 21 | 74.87496 | 6.187 | 1.48749 / 70.24 | element 12 |
| 22 | -69.32387 | 0.5 | air |  |
| 23 | 139.01219 | 8.664 | 1.497 / 81.55 | element 13 |
| 24 | -39.89731 | d24 | air |  |
| 25 | 76.7362 | 5.07 | 1.84666 / 23.78 | element 14 |
| 26 | 736.82336 | 2.5 | air |  |
| 27 | infinity | 43 | 1.5168 / 64.17 | glass block or cover glass |
| 28 | infinity | 5 | air |  |
| 29 | infinity | 23 | 1.80518 / 25.43 | glass block or cover glass |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 4.90318E-06 | -3.5252E-09 | 7.44657E-11 | -2.05527E-13 | 2.8578E-16 |
| 6 | 0 | -5.04603E-06 | -7.75851E-09 | 5.56694E-11 | -1.76811E-13 | 2.15243E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.3 | mm | 0.121 | printed | Table 3 in text.md |
| bf_1 | paraxial image distance from the last surface | position 1 | 10.167 | mm | 0.1818 | printed | Table 3 in text.md |
| bf_2 | paraxial image distance from the last surface | position 2 | 10.167 | mm | 0.2370729966 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 48.7 | mm | 0.195 | printed | Table 3 in text.md |
| bf_3 | paraxial image distance from the last surface | position 3 | 10.167 | mm | 0.2922 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. Used is 3 m: at this distance the image of all zoom positions
  of embodiments 2 and 3 lies at the printed place, to 0.02 mm.
- Thickness d6: the patent prints 1.477, used is 11.477. Only then the focal lengths and the image
  place come out; embodiments 1 and 2 have 10.9 and 12.1 mm there.
- The table was read by an AI from the text of the patent and traced before it was taken.
