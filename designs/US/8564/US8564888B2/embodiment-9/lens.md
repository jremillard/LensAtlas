# Zoom lens, 7 elements, 4.538 to 12.88 mm, f/3.34 to 5.21

- lens: US8564888B2/embodiment-9
- source: US8564888B2
- example: Numerical Embodiment 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.538 to 12.88
- f_number: 3.34 to 5.21
- half_field_deg: 36.31 to 12.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Variable power optical system and image pickup
apparatus having the same". It has 7 elements and 9 aspheric surfaces. The focal length is 4.538 to
12.88 mm at f/3.34 to 5.21, with a half field of 36.31 to 12.32 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 4.538 | 3.339 | 36.312 | 4.526 | 0.863 | 1.028 | 1.714 |
| 2 | 7.64 | 4.651 | 21.178 | 2.251 | 0.766 | 3.465 | 1.655 |
| 3 | 12.88 | 5.209 | 12.323 | 0.195 | 4.061 | 2.347 | 1.526 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.3192 | 0.4988 | 1.76802 / 49.24 | element 1, asphere |
| 2 | 3.7522 | 0.4683 | 1.63387 / 23.38 | element 2, conic |
| 3 | 11.3663 | d3 | air | asphere |
| 4 | 2.6413 | 0.8593 | 1.6935 / 53.21 | element 3, asphere |
| 5 | -9.2555 | 0.1569 | air | asphere |
| 6 | infinity | 0.1202 | air | stop |
| 7 | 6.3775 | 0.6959 | 1.76802 / 49.24 | element 4, asphere |
| 8 | -17.746 | 0.4046 | 1.84666 / 23.78 | element 5 |
| 9 | 2.576 | d9 | air | asphere |
| 10 | -2150.7307 | 0.4011 | 1.58913 / 61.14 | element 6, asphere |
| 11 | 8.3413 | d11 | air | asphere |
| 12 | -7.5498 | 0.9821 | 1.82114 / 24.06 | element 7, conic |
| 13 | -4.0253 | d13 | air | asphere |
| 14 | infinity | 0.3796 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -55.536 | -9.0598E-03 | 1.14637E-03 | -5.5175E-05 |
| 2 | -5.943 | 0 | 0 | 0 |
| 3 | 3.375 | -8.51272E-03 | 1.43185E-03 | -6.70214E-05 |
| 4 | -2.992 | 1.71186E-02 | -1.00737E-03 | 4.64173E-04 |
| 5 | -0.989 | 8.39214E-03 | -8.19252E-04 | 2.03175E-04 |
| 7 | 0.788 | 5.33856E-03 | -1.80989E-03 | -4.20069E-04 |
| 9 | 1.499 | 6.20768E-03 | -5.6449E-04 | -1.23795E-04 |
| 10 | 958794.047 | 1.75804E-03 | 1.99109E-03 | -4.76253E-04 |
| 11 | -0.095 | 3.52958E-03 | 1.43329E-03 | -3.48716E-04 |
| 12 | -0.216 | 0 | 0 | 0 |
| 13 | -0.637 | 4.61435E-04 | -1.26973E-04 | -1.09864E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.538 | mm | 0.0182 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.364 | mm | 0.00946 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.312 deg, position 1 | 2.9 | mm | 0.058 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 7.64 | mm | 0.0306 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.306 | mm | 0.00922 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 12.88 | mm | 0.0515 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.176 | mm | 0.0087 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
