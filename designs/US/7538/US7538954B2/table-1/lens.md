# Zoom lens, 9 elements, 8 to 23.6 mm, f/2 to 4.1

- lens: US7538954B2/table-1
- source: US7538954B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 23.6
- f_number: 2 to 4.1
- half_field_deg: 31.6 to 11.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 9 elements and 5 aspheric
surfaces. The focal length is 8 to 23.6 mm at f/2 to 4.1, with a half field of 31.6 to 11.2 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 6, at the distance s6 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | s6 | d13 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8 | 2 | 31.6 | 16.99 | 16.49 | 5.47 | 4.13 | -0.021478 |
| 2 | 13.5 | 2.7 | 19.3 | 7.11 | 6.61 | 11.69 | 3.58 | -0.028089 |
| 3 | 23.6 | 4.1 | 11.2 | 1 | 0.5 | 22.14 | 2.5 | -0.059907 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.702 | 0.8 | 1.883 / 40.8 | element 1 |
| 2 | 9.106 | 2.48 | air |  |
| 3 | -70.872 | 0.7 | 1.74528 / 35.7 | element 2 |
| 4 | 29.44 | 1.48 | air |  |
| 5 | 24.2 | 2.03 | 1.84666 / 23.8 | element 3, asphere |
| 6 | -147.188 | d6 | air | asphere |
| 7 | 8.362 | 2.91 | 1.6935 / 53.2 | element 4, asphere |
| 8 | -34.814 | 0.2 | air | asphere |
| 9 | 19.036 | 2.53 | 1.83399 / 43.1 | element 5 |
| 10 | -9.066 | 0.89 | 1.70632 / 30.7 | element 6 |
| 11 | 5.07 | 1.23 | air |  |
| 12 | -39.061 | 1.26 | 1.48749 / 70.2 | element 7 |
| 13 | -23.988 | d13 | air |  |
| 14 | 27.246 | 2.91 | 1.6935 / 53.2 | element 8, asphere |
| 15 | -12 | 0.8 | 1.75 / 27.7 | element 9 |
| 16 | -29.279 | d16 | air |  |
| 17 | infinity | 1 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | -0.79125 | 3.4631E-06 | -1.6126E-06 | 1.202E-09 | 2.2694E-11 | -4.7834E-14 |
| 6 | -0.007711 | -4.4893E-05 | -1.6638E-06 | 1.6028E-09 | 9.9681E-11 | -2.4372E-12 |
| 7 | -0.0040338 | -2.2635E-04 | -2.3401E-06 | -4.1674E-09 | -1.0018E-09 | 2.3103E-12 |
| 8 | -4.5211 | 1.4036E-04 | -6.8324E-07 | -1.7698E-08 | 1.9191E-10 | 7.0192E-12 |
| 14 | 0.36241 | -4.4445E-05 | 4.7204E-06 | -1.9402E-07 | 2.5675E-09 | 7.2769E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 13.5 | mm | 0.054 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 23.6 | mm | 0.0944 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent puts it 0.5 in front of surface 7.
