# Zoom lens, 8 elements, 5.63 to 12.38 mm, f/2.88 to 5.05

- lens: US11789247B2/example-7
- source: US11789247B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.63 to 12.38
- f_number: 2.88 to 5.05
- half_field_deg: 48.27 to 32.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
8 elements and 5 aspheric surfaces. The focal length is 5.63 to 12.38 mm at f/2.88 to 5.05, with a
half field of 48.27 to 32.51 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.63 | 2.88 | 48.27 | 10.02 | 3.16 | 2.47 | 2.46 |
| 2 | 8.78 | 4.22 | 40.18 | 4.13 | 3.72 | 6.24 | 2.18 |
| 3 | 12.38 | 5.05 | 32.51 | 0.83 | 4.82 | 9.41 | 1.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.875 | 0.85 | 1.88202 / 37.2 | element 1, asphere |
| 2 | 5.706 | 5.64 | air | asphere |
| 3 | -19.128 | 0.55 | 1.48749 / 70.2 | element 2 |
| 4 | 17.432 | 2.4 | 2.0033 / 28.3 | element 3 |
| 5 | -80.496 | d5 | air |  |
| 6 | infinity | 0.3 | air | stop |
| 7 | 5.45 | 2.5 | 1.83441 / 37.3 | element 4, asphere |
| 8 | 78.786 | 0.86 | air | asphere |
| 9 | -55.812 | 0.4 | 2.0033 / 28.3 | element 5 |
| 10 | 3.799 | 2.99 | 1.59282 / 68.6 | element 6 |
| 11 | -9.321 | d11 | air |  |
| 12 | -22.221 | 0.5 | 1.88202 / 37.2 | element 7 |
| 13 | -140.117 | d13 | air | asphere |
| 14 | 33.921 | 2.31 | 1.883 / 40.8 | element 8 |
| 15 | -60.268 | d15 | air |  |
| 16 | infinity | 0.59 | 1.51633 / 64.1 |  |
| 17 | infinity | 0.71 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.0717E-05 | -2.85713E-06 | 5.02508E-08 | -3.81457E-10 | 7.33573E-13 | 0 |
| 2 | -1.24102 | 3.9684E-04 | 8.12447E-06 | -7.05549E-07 | 2.23124E-08 | -2.66763E-10 | 2.66619E-13 |
| 7 | 0 | 8.43915E-05 | 3.26318E-05 | -2.01858E-06 | 2.88916E-07 | 0 | 0 |
| 8 | 0 | 9.5114E-04 | 5.74619E-05 | -3.62256E-06 | 8.31994E-07 | 0 | 0 |
| 13 | 0 | 2.97058E-04 | -7.8337E-06 | 4.69427E-07 | -1.4792E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.63 | mm | 0.0225 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.68 | mm | 0.0187 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 48.27 deg, position 1 | 6.31 | mm | 0.126 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 8.78 | mm | 0.0351 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.41 | mm | 0.0176 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 40.18 deg, position 2 | 7.42 | mm | 0.148 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 12.38 | mm | 0.0495 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.18 | mm | 0.0167 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 32.51 deg, position 3 | 7.89 | mm | 0.158 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_1` (calculated 4.70188): printed BF 4.68 is the spacing sum; paraxial focus
  is 4.702.
- **Doubtful values** `ih_1` (calculated 5.42001), `ih_2` (calculated 7.00527): the printed height
  is that without distortion.
- **Doubtful value** `bf_2` (calculated 4.43136): printed BF 4.41 is the spacing sum; paraxial focus
  is 4.431.
- **Doubtful value** `bf_3` (calculated 4.22224): printed BF 4.18 is the spacing sum; paraxial focus
  is 4.222.
