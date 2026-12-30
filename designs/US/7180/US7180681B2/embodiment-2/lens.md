# Zoom lens, 11 elements, 5.21 to 49.6 mm, f/1.63 to 2.37

- lens: US7180681B2/embodiment-2
- source: US7180681B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.21 to 49.6
- f_number: 1.63 to 2.37
- half_field_deg: 32 to 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Varifocal lens with independent image plane
position adjustment". It has 11 elements and 2 aspheric surfaces. The focal length is 5.21 to 49.6
mm at f/1.63 to 2.37, with a half field of 32 to 3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.21 | 1.63 | 32 | 0.48 | 18.501 | 5.22 | 4 | 0.875428 |
| 2 | 27.4 | 2.08 | 6 | 13.14 | 5.841 | 1.509 | 7.713 | 0.87568 |
| 3 | 49.6 | 2.37 | 3 | 16.534 | 2.446 | 5.292 | 3.93 | 0.878312 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.9777 | 1.1 | 1.80518 / 25.4 | element 1 |
| 2 | 21.2506 | 5.69 | 1.497 / 81.5 | element 2 |
| 3 | -110.732 | 0.1 | air |  |
| 4 | 19.6409 | 3.351 | 1.58913 / 61.1 | element 3 |
| 5 | 79.9994 | d5 | air |  |
| 6 | 46.0587 | 0.65 | 1.8061 / 33.3 | element 4 |
| 7 | 7.3039 | 2.878 | air |  |
| 8 | -9.2476 | 0.65 | 1.804 / 46.6 | element 5 |
| 9 | 9.9378 | 2.275 | 1.92286 / 18.9 | element 6 |
| 10 | -103.441 | d10 | air |  |
| 11 | 14.074 | 4.701 | 1.62299 / 58.2 | element 7 |
| 12 | -9.1744 | 0.65 | 1.8061 / 33.3 | element 8 |
| 13 | -38.8724 | d13 | air |  |
| 14 | 13.8237 | 3.282 | 1.58913 / 61.1 | element 9, asphere |
| 15 | -22.4108 | 0.469 | air | asphere |
| 16 | 94.0208 | 3.88 | 1.6727 / 32.1 | element 10 |
| 17 | 6.9808 | 0.2 | air |  |
| 18 | 7.9905 | 3.43 | 1.48749 / 70.2 | element 11 |
| 19 | -34.1037 | d19 | air |  |
| 20 | infinity | 4 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 14 | -0.568634 | -5.20957E-05 | -1.48437E-04 | 2.91878E-06 | -3.03768E-06 | -1.70468E-06 | 8.78426E-07 | -1.54981E-07 |
| 15 | 1.06695 | -1.92857E-04 | 1.965E-04 | -5.76613E-05 | 8.13967E-06 | -5.80924E-06 | 2.36637E-06 | -4.24741E-07 |

| surface | A10 |
|---|---|
| 14 | 7.62028E-09 |
| 15 | 2.67942E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.21 | mm | 0.0208 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 27.4 | mm | 0.11 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 49.6 | mm | 0.198 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens group (surfaces 10 and 11).
  Its distance is not printed.
