# Zoom lens, 17 elements, 18.1 to 100 mm, f/3.35 to 5.6

- lens: US10222594B2/embodiment-5
- source: US10222594B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.1 to 100
- f_number: 3.35 to 5.6
- half_field_deg: 37.04 to 7.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 17 elements and 3 aspheric surfaces. The focal length is 18.1 to 100 mm
at f/3.35 to 5.6, with a half field of 37.04 to 7.78 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d24 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.1 | 3.35 | 37.04 | 0.73 | 22.07 | 2.19 | 14.32 | 1.5 |
| 2 | 44.41 | 4.7 | 17.1 | 15.44 | 8.04 | 4.58 | 10.21 | 17.33 |
| 3 | 100 | 5.6 | 7.78 | 36.74 | 3 | 2.77 | 11.26 | 27.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.605 | 1.6 | 1.91082 / 35.3 | element 1 |
| 2 | 58.122 | 5.92 | 1.497 / 81.5 | element 2 |
| 3 | -244.066 | 0.15 | air |  |
| 4 | 48.149 | 4.75 | 1.59522 / 67.7 | element 3 |
| 5 | 294.08 | d5 | air |  |
| 6 | 65.163 | 1.1 | 1.95375 / 32.3 | element 4 |
| 7 | 13.478 | 6.02 | air |  |
| 8 | -31.204 | 0.8 | 1.7725 / 49.6 | element 5 |
| 9 | 55.267 | 0.15 | air |  |
| 10 | 27.307 | 4.51 | 1.84666 / 23.9 | element 6 |
| 11 | -34.858 | 1.73 | air |  |
| 12 | -20.085 | 0.85 | 1.6968 / 55.5 | element 7 |
| 13 | -65.323 | d13 | air |  |
| 14 | infinity | 1.99 | air | stop |
| 15 | 13.29 | 4.12 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -69.801 | 1.1 | air | asphere |
| 17 | 25.242 | 0.74 | 1.83481 / 42.7 | element 9 |
| 18 | 12.854 | 1.29 | air |  |
| 19 | 28.547 | 0.6 | 1.90366 / 31.3 | element 10 |
| 20 | 13.758 | 2.8 | 1.6968 / 55.5 | element 11 |
| 21 | 294.21 | 3.1 | air |  |
| 22 | 106.272 | 3.35 | 1.51633 / 64.1 | element 12 |
| 23 | -12.282 | 0.78 | 2.00069 / 25.5 | element 13 |
| 24 | -16.562 | d24 | air |  |
| 25 | 38.064 | 1.56 | 1.89286 / 20.4 | element 14 |
| 26 | 176.176 | 0.78 | 1.74951 / 35.3 | element 15 |
| 27 | 15.663 | d27 | air |  |
| 28 | -10.833 | 1.8 | 1.5316 / 55.8 | element 16 |
| 29 | -14.589 | d29 | air | asphere |
| 30 | -34.238 | 1.97 | 1.762 / 40.1 | element 17 |
| 31 | -25.948 | 4.85 | air |  |
| 32 | infinity | 1 | 1.544 / 60 |  |
| 33 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | -3.92563E-05 | -5.42634E-08 | 9.79745E-10 | -1.69466E-11 |
| 16 | 0 | 3.96295E-05 | -4.82165E-08 | 2.47142E-09 | -2.63605E-11 |
| 29 | 0 | -1.74255E-05 | -1.3189E-07 | 7.00225E-10 | -9.96256E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.1 | mm | 0.0724 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 44.41 | mm | 0.178 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 100 | mm | 0.4 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
