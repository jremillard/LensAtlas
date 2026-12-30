# Zoom lens, 14 elements, 5.2 to 34.99 mm, f/3.54 to 5.23

- lens: US7623298B2/embodiment-1
- source: US7623298B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 34.99
- f_number: 3.54 to 5.23
- half_field_deg: 40.27 to 6.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera apparatus, and portable
information terminal apparatus". It has 14 elements and 6 aspheric surfaces. The focal length is 5.2
to 34.99 mm at f/3.54 to 5.23, with a half field of 40.27 to 6.64 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d20 | d23 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.2 | 3.54 | 40.27 | 15.2265 | 0.4999 | 8.0965 | 0.9994 | 10.7991 | 0.548303 |
| 2 | 13.49 | 4.77 | not given | 3.7898 | 4.2025 | 1.4275 | 9.3119 | 16.8947 | 0.52562 |
| 3 | 34.99 | 5.23 | 6.64 | 0.5066 | 16.1505 | 0.4971 | 17.703 | 0.765 | 0.529488 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 876.359 | 1 | 1.864 / 40.58 | element 1, asphere |
| 2 | 12.574 | 5.17 | air | asphere |
| 3 | infinity | 6.6 | 1.92286 / 18.9 |  |
| 4 | infinity | 6.6 | 1.92286 / 18.9 |  |
| 5 | infinity | 0.1 | air |  |
| 6 | 62.088 | 1 | 1.834 / 37.16 | element 2 |
| 7 | 14.6 | 1.88 | 1.80518 / 25.42 | element 3 |
| 8 | 29.342 | d8 | air |  |
| 9 | 18.221 | 2.77 | 1.8061 / 40.88 | element 4, asphere |
| 10 | -55.564 | 0.1 | air |  |
| 11 | 37.802 | 1 | 1.84666 / 23.78 | element 5 |
| 12 | 15.727 | 3.84 | 1.497 / 81.54 | element 6 |
| 13 | -18.243 | d13 | air |  |
| 14 | -17.979 | 1 | 1.8061 / 40.88 | element 7 |
| 15 | 6.859 | 0.17 | air |  |
| 16 | 7.697 | 1.55 | 1.80809 / 22.76 | element 8 |
| 17 | -72.436 | 0.5 | air |  |
| 18 | infinity | 0.5 | air | stop |
| 19 | 371.376 | 1 | 1.7432 / 49.29 | element 9 |
| 20 | 11.44 | d20 | air | asphere |
| 21 | 16.989 | 3.13 | 1.497 / 81.54 | element 10, asphere |
| 22 | -8.024 | 1 | 1.80518 / 25.42 | element 11 |
| 23 | -13.315 | d23 | air |  |
| 24 | 21.068 | 3.82 | 1.48749 / 70.24 | element 12 |
| 25 | -8.624 | 2 | 1.7495 / 35.28 | element 13 |
| 26 | -15.551 | d26 | air |  |
| 27 | -8 | 2 | 1.51633 / 64.14 | element 14 |
| 28 | -12.237 | 2.3 | air | asphere |
| 29 | infinity | 0.8 | 1.5 / 64 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.23E-04 | -9.31E-07 | 1.06E-09 | 1.53E-12 |
| 2 | 0 | 2E-04 | 4.28E-07 | 1.38E-08 | -1.76E-10 |
| 9 | 0 | -5.87E-05 | 4.7E-08 | -6.47E-10 | 3.54E-12 |
| 20 | 0 | -3.27E-04 | 1.74E-06 | -7.18E-07 | 2.73E-08 |
| 21 | 0 | -4.6E-05 | 1.97E-06 | -6.33E-08 | 1.57E-09 |
| 28 | 0 | -2.68E-04 | 1.63E-05 | -9.89E-07 | 1.71E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 13.49 | mm | 0.054 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 34.99 | mm | 0.14 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
