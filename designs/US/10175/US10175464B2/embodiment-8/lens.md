# Zoom lens, 10 elements, 15.45 to 44.45 mm, f/3.58 to 6.44

- lens: US10175464B2/embodiment-8
- source: US10175464B2
- example: Numerical Embodiment 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 44.45
- f_number: 3.58 to 6.44
- half_field_deg: 41.48 to 17.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 6 aspheric surfaces. The focal length is 15.45 to 44.45
mm at f/3.58 to 6.44, with a half field of 41.48 to 17.08 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 15.45 | 3.58 | 41.48 | 24.49 | 1.5 | 6.22 | 4.05 |
| 2 | 30 | 4.96 | 24.48 | 7.1 | 2.65 | 5.07 | 16.16 |
| 3 | 44.45 | 6.44 | 17.08 | 1.66 | 3.04 | 4.68 | 29.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.569 | 1.5 | 1.804 / 46.6 | element 1 |
| 2 | 12.353 | 7.28 | air |  |
| 3 | 153.534 | 2 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 50.477 | 0.2 | air | asphere |
| 5 | 38.046 | 1.92 | 1.92286 / 18.9 | element 3 |
| 6 | 75.889 | d6 | air |  |
| 7 | 421.12 | 1.48 | 1.48749 / 70.2 | element 4 |
| 8 | -40.209 | 1 | air |  |
| 9 | 12.112 | 3.25 | 1.6935 / 53.2 | element 5 |
| 10 | -204.584 | 0.93 | 1.84666 / 23.9 | element 6 |
| 11 | 34.799 | 1.85 | air |  |
| 12 | infinity | 1.75 | air | stop |
| 13 | 106.057 | 1.67 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -27.812 | d14 | air | asphere |
| 15 | 49.041 | 0.7 | 1.90366 / 31.3 | element 8 |
| 16 | 15.648 | d16 | air |  |
| 17 | -16.765 | 1.3 | 1.52996 / 55.8 | element 9, asphere |
| 18 | -25.988 | d18 | air | asphere |
| 19 | -77.439 | 3.99 | 1.61405 / 55 | element 10 |
| 20 | -25.775 | 0.2 | air |  |
| 21 | infinity | 10.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -5.68175E-05 | 5.45347E-07 | -6.57928E-09 | 5.78459E-11 | -2.54252E-13 |
| 4 | 0 | -8.63252E-05 | 4.5944E-07 | -6.0124E-09 | 4.24996E-11 | -2.01423E-13 |
| 13 | 0 | -2.34601E-04 | -4.86415E-06 | 4.0678E-07 | -8.54092E-09 | 0 |
| 14 | 0 | -1.06387E-04 | -3.29772E-06 | 4.04274E-07 | -9.45901E-09 | 0 |
| 17 | 0 | -2.3414E-04 | 1.26198E-05 | -9.96591E-07 | 3.44462E-08 | -4.36551E-10 |
| 18 | 0 | -9.1218E-05 | 7.47765E-06 | -4.31892E-07 | 1.19972E-08 | -1.18378E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 10.8 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 10.8 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 44.45 | mm | 0.178 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 10.8 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 10.7326): printed BF is the last spacing d plus the FS-stop
  distance; the paraxial focus differs from it by 0.07-0.11 mm at this position.
