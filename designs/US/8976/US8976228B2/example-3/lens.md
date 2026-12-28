# Zoom lens, 11 elements, 15.64 to 59.57 mm, f/2.88 to 5.94

- lens: US8976228B2/example-3
- source: US8976228B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.64 to 59.57
- f_number: 2.88 to 5.94
- half_field_deg: 33.46 to 11.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 11 elements and 5 aspheric surfaces. The focal length is 15.64 to 59.57 mm at
f/2.88 to 5.94, with a half field of 33.46 to 11.16 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d20 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.64 | 2.88 | 33.46 | 1 | 20.08 | 0.5 | 9.92 | 5.41 |
| 2 | 30.65 | 4.58 | 20.68 | 7.62 | 7.49 | 5.63 | 14.25 | 6.73 |
| 3 | 59.57 | 5.94 | 11.16 | 19.81 | 0.7 | 1.18 | 30.32 | 5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 300.187 | 1.7 | 1.84666 / 23.9 | element 1 |
| 2 | 82 | 0.12 | air |  |
| 3 | 87 | 2.8 | 1.7725 / 49.6 | element 2 |
| 4 | -566.162 | 0.15 | air |  |
| 5 | 48.774 | 2.4 | 1.7725 / 49.6 | element 3 |
| 6 | 167.526 | d6 | air |  |
| 7 | 537.928 | 1.3 | 1.84954 / 40.1 | element 4, asphere |
| 8 | 15.093 | 5.39 | air | asphere |
| 9 | -48.852 | 0.9 | 1.6968 / 55.5 | element 5 |
| 10 | 72.771 | 0.15 | air |  |
| 11 | 23.669 | 2.2 | 1.94595 / 18 | element 6 |
| 12 | 54.87 | d12 | air |  |
| 13 | 14.287 | 2.6 | 1.84954 / 40.1 | element 7, asphere |
| 14 | 140.012 | 0.15 | air | asphere |
| 15 | 11.926 | 3.6 | 1.7725 / 49.6 | element 8 |
| 16 | -157.866 | 0.5 | 1.80518 / 25.5 | element 9 |
| 17 | 7.261 | 1.6 | air |  |
| 18 | -233.033 | 1.7 | 1.59282 / 68.6 | element 10 |
| 19 | -32.336 | 1.07 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | infinity | d21 | air |  |
| 22 | 962.619 | 4.4 | 1.6935 / 53.2 | element 11 |
| 23 | -35.905 | d23 | air | asphere |
| 24 | infinity | 3.25 | 1.51633 / 64.1 |  |
| 25 | infinity | 2.28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1967.12 | 1.56634E-06 | -2.85082E-09 | 0 | 0 |
| 8 | 0.0439249 | 6.18877E-06 | 1.10403E-07 | -5.35382E-10 | 5.7748E-12 |
| 13 | -0.784128 | 8.48751E-06 | -3.57373E-07 | 7.93069E-09 | -2.03928E-10 |
| 14 | -197.472 | 1.20159E-05 | -1.42408E-07 | -7.66982E-09 | 0 |
| 23 | -2.36065 | -1.42384E-05 | -1.05254E-07 | 9.12861E-10 | -2.34E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.64 | mm | 0.0626 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.83 | mm | 0.0393 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.46 deg, position 1 | 10.34 | mm | 0.207 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 30.65 | mm | 0.123 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.15 | mm | 0.0446 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.68 deg, position 2 | 11.57 | mm | 0.231 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 59.57 | mm | 0.238 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.42 | mm | 0.0377 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.16 deg, position 3 | 11.75 | mm | 0.235 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 9.15687), `ih_2` (calculated 11.1468), `ih_3` (calculated
  11.4346): the printed height is that without distortion.
