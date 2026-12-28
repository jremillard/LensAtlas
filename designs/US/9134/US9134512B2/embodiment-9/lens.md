# Zoom lens, 18 elements, 18.87 to 239.7 mm, f/3.15 to 5.71

- lens: US9134512B2/embodiment-9
- source: US9134512B2
- example: Numerical Embodiment 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.87 to 239.7
- f_number: 3.15 to 5.71
- half_field_deg: 35.9 to 3.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 18 elements and 4 aspheric surfaces. The focal length is 18.87 to 239.7 mm at
f/3.15 to 5.71, with a half field of 35.9 to 3.26 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d29 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.87 | 3.15 | 35.9 | 0.77 | 31.31 | 1.73 | 11.8 | 2.17 | 37.71 |
| 2 | 70.18 | 4.68 | 11.01 | 30.75 | 8.85 | 9.1 | 4.43 | 5.4 | 56.94 |
| 3 | 239.7 | 5.71 | 3.26 | 60.73 | 0.32 | 12.29 | 1.24 | 0.94 | 69.92 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.225 | 1.5 | 1.801 / 35 | element 1 |
| 2 | 58.096 | 8.6 | 1.43875 / 94.9 | element 2 |
| 3 | -250.533 | 0.12 | air |  |
| 4 | 57.401 | 5.12 | 1.43875 / 94.9 | element 3 |
| 5 | 187.731 | d5 | air |  |
| 6 | 89.048 | 1.5 | 1.854 / 40.4 | element 4, asphere |
| 7 | 16.392 | 6 | air |  |
| 8 | -41.056 | 1.2 | 1.883 / 40.8 | element 5 |
| 9 | 44.973 | 0.15 | air |  |
| 10 | 33.211 | 4.83 | 1.84666 / 23.9 | element 6 |
| 11 | -33.154 | 0.65 | air |  |
| 12 | -23.51 | 1.1 | 1.804 / 46.6 | element 7 |
| 13 | -92.766 | d13 | air |  |
| 14 | infinity | 0.75 | air | stop |
| 15 | 23.534 | 2.85 | 1.68893 / 31.1 | element 8 |
| 16 | 188.709 | 0.1 | air | asphere |
| 17 | 39.015 | 1 | 1.80518 / 25.4 | element 9 |
| 18 | 15.11 | 5.89 | 1.48749 / 70.2 | element 10 |
| 19 | -66.433 | d19 | air |  |
| 20 | -29.388 | 3.88 | 1.80518 / 25.4 | element 11, asphere |
| 21 | -16.392 | 1 | 1.6223 / 53.2 | element 12 |
| 22 | 58.889 | d22 | air |  |
| 23 | 53.929 | 5.01 | 1.48749 / 70.2 | element 13, asphere |
| 24 | -25.927 | 0.1 | air |  |
| 25 | -394.712 | 3.8 | 1.43875 / 94.9 | element 14 |
| 26 | -24.576 | 1.25 | 1.84666 / 23.9 | element 15 |
| 27 | -119.423 | 0.1 | air |  |
| 28 | 50.435 | 4.46 | 1.741 / 52.6 | element 16 |
| 29 | -58.015 | d29 | air |  |
| 30 | 120.618 | 2.62 | 1.80809 / 22.8 | element 17 |
| 31 | -118.028 | 1 | 1.7725 / 49.6 | element 18 |
| 32 | 26.456 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.19405E-06 | 1.52063E-08 | -1.33705E-10 | 3.65346E-13 |
| 16 | 0 | 7.69558E-06 | 1.39771E-08 | -6.74331E-11 | 0 |
| 20 | 0 | 2.95464E-06 | 1.01796E-08 | -1.83369E-10 | 6.01235E-13 |
| 23 | 0 | -2.05239E-05 | 1.51354E-08 | -2.24418E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.87 | mm | 0.0755 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 70.18 | mm | 0.281 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 239.7 | mm | 0.959 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
