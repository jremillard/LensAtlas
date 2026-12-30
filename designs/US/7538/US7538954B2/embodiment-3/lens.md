# Zoom lens, 9 elements, 8 to 23.6 mm, f/2 to 4

- lens: US7538954B2/embodiment-3
- source: US7538954B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 23.6
- f_number: 2 to 4
- half_field_deg: 31.7 to 11.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 9 elements and 5 aspheric
surfaces. The focal length is 8 to 23.6 mm at f/2 to 4, with a half field of 31.7 to 11.2 degrees.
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
| 1 | 8 | 2 | 31.7 | 17.31 | 16.91 | 4.96 | 5.01 | -0.005029 |
| 2 | 13.5 | 2.7 | 19.4 | 6.86 | 6.46 | 10.51 | 4.66 | -0.014224 |
| 3 | 23.6 | 4 | 11.2 | 1.02 | 0.62 | 21.67 | 2 | -0.012731 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.071 | 0.9 | 1.883 / 40.8 | element 1 |
| 2 | 9.175 | 2.21 | air |  |
| 3 | 99.207 | 0.8 | 1.75148 / 37.4 | element 2 |
| 4 | 15.036 | 1.64 | air |  |
| 5 | 16.442 | 2.01 | 1.84666 / 23.8 | element 3, asphere |
| 6 | 59.06 | d6 | air | asphere |
| 7 | 8.502 | 2.53 | 1.7725 / 49.6 | element 4, asphere |
| 8 | -104.529 | 0.2 | air | asphere |
| 9 | 30.853 | 2.43 | 1.8494 / 43.4 | element 5 |
| 10 | -8.809 | 0.84 | 1.66073 / 31.2 | element 6 |
| 11 | 5.468 | 1.14 | air |  |
| 12 | -142.212 | 1.21 | 1.487 / 71.5 | element 7 |
| 13 | -18.745 | d13 | air |  |
| 14 | 25.747 | 2.6 | 1.58913 / 61.2 | element 8, asphere |
| 15 | -13.16 | 0.7 | 1.72511 / 28.7 | element 9 |
| 16 | -41.848 | d16 | air |  |
| 17 | infinity | 1 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | -0.31892 | -8.6152E-06 | -1.7048E-06 | 2.4906E-08 | 7.0283E-12 | 3.6549E-12 |
| 6 | 25.48 | -7.8648E-05 | -1.4196E-06 | 5.5041E-09 | 5.8774E-10 | -3.1411E-12 |
| 7 | 0.087963 | -1.7294E-04 | -2.5771E-06 | 2.4522E-09 | -2.4805E-09 | -8.5975E-11 |
| 8 | 11.349 | 1.994E-04 | -6.8541E-08 | -7.6962E-08 | -1.1793E-09 | -3.8424E-11 |
| 14 | 9.0834 | -9.1048E-05 | 9.1774E-06 | -4.7978E-07 | 9.3997E-09 | -1.5408E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 13.5 | mm | 0.054 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 23.6 | mm | 0.0944 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent puts it 0.4 in front of surface 7.
