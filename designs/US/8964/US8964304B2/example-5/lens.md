# Zoom lens, 7 elements, 4.16 to 31.55 mm, f/3.26 to 5.77

- lens: US8964304B2/example-5
- source: US8964304B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.16 to 31.55
- f_number: 3.26 to 5.77
- half_field_deg: 38.69 to 7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the same". It has 7 elements and 7 aspheric surfaces. The focal length is 4.16 to 31.55 mm at
f/3.26 to 5.77, with a half field of 38.69 to 7 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 4.16 | 3.26 | 38.69 | 1.33 | 15.16 | 4.47 | 1.8 |
| 2 | 6.69 | 3.72 | 30.06 | 2.6 | 7.73 | 4.83 | 3.53 |
| 3 | 16.19 | 4.81 | 13.46 | 12.74 | 2.22 | 8.25 | 5.53 |
| 4 | 31.55 | 5.77 | 7 | 21.54 | 0.7 | 13.42 | 3.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.389 | 0.7 | 2.16434 / 24.1 | element 1 |
| 2 | 16.101 | 3.26 | 1.804 / 46.6 | element 2 |
| 3 | 124.243 | d3 | air |  |
| 4 | -50.894 | 0.7 | 1.864 / 40.6 | element 3, asphere |
| 5 | 4.542 | 1.76 | air | asphere |
| 6 | 8.348 | 1.51 | 1.95906 / 17.5 | element 4 |
| 7 | 16.651 | d7 | air |  |
| 8 | 4.707 | 1.59 | 1.62263 / 58.2 | element 5, asphere |
| 9 | -12.958 | 0.6 | air | asphere |
| 10 | 5.434 | 0.75 | 1.94595 / 18 | element 6 |
| 11 | 3.135 | 0.7 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | 9.686 | 1.97 | 1.4971 / 81.6 | element 7, asphere |
| 14 | -45.782 | d14 | air | asphere |
| 15 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 0 | 0 | 0 | 2.57466E-07 | -1.68159E-08 | 2.84318E-10 | 0 |
| 5 | -0.581193 | -2.37232E-04 | 1.90222E-05 | -9.25797E-05 | 2.26531E-05 | -4.57466E-07 | -2.81239E-08 | 8.37155E-10 |
| 8 | -1.44022 | 0 | -2.99313E-04 | 0 | -1.75512E-04 | 7.18376E-07 | -4.35454E-06 | 0 |
| 9 | 0 | 0 | -4.77281E-04 | 0 | -1.85557E-04 | -1.97197E-05 | 0 | 0 |
| 11 | 0.0120325 | 0 | -1.5093E-04 | 0 | 4.17933E-05 | 0 | 0 | 0 |
| 13 | -0.266156 | -1.52365E-03 | 5.49882E-04 | 0 | -1.15577E-05 | 2.64659E-07 | 0 | 0 |
| 14 | 0 | 0 | 5.79508E-05 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.16 | mm | 0.0166 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.83 | mm | 0.0113 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 6.69 | mm | 0.0268 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.56 | mm | 0.0182 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 16.19 | mm | 0.0648 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.56 | mm | 0.0262 | printed | TABLE-US-00005 or the text next to it |
| f_4 | focal length | position 4 | 31.55 | mm | 0.126 | printed | TABLE-US-00005 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.73 | mm | 0.0189 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
