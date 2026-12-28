# Zoom lens, 7 elements, 3.71 to 23.15 mm, f/2.78 to 7.06

- lens: US7961405B2/example-3
- source: US7961405B2
- example: Numerical Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.71 to 23.15
- f_number: 2.78 to 7.06
- half_field_deg: 38.97 to 9.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus including the
same". It has 7 elements and 4 aspheric surfaces. The focal length is 3.71 to 23.15 mm at f/2.78 to
7.06, with a half field of 38.97 to 9.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 3.71 | 2.78 | 38.97 | 16.23 | 3.28 | 3.22 |
| 2 | 10.66 | 4.56 | 19.98 | 3.9 | 11.29 | 3.13 |
| 3 | 23.15 | 7.06 | 9.5 | 0.35 | 25.53 | 2.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -51.261 | 1.05 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 5.402 | 1.69 | air | asphere |
| 3 | 9.249 | 1.7 | 2.14352 / 17.8 | element 2 |
| 4 | 15.787 | d4 | air |  |
| 5 | 5.835 | 1.56 | 1.84954 / 40.1 | element 3, asphere |
| 6 | 44.039 | 0.2 | air |  |
| 7 | 7.665 | 1.1 | 1.804 / 46.6 | element 4 |
| 8 | -29.253 | 0.4 | 2.00069 / 25.5 | element 5 |
| 9 | 4.515 | 0.82 | air |  |
| 10 | 39.55 | 0.9 | 1.7725 / 49.6 | element 6 |
| 11 | -12.53 | 0.5 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | infinity | d13 | air |  |
| 14 | -38.095 | 1.7 | 1.7433 / 49.3 | element 7, asphere |
| 15 | -12.928 | d15 | air |  |
| 16 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 17 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 34.1214 | 3.60248E-05 | 2.28003E-06 | -2.851E-08 | 8.30706E-11 |
| 2 | -2.20877 | 1.19532E-03 | -1.2175E-05 | 4.66646E-07 | -9.65086E-09 |
| 5 | -0.223151 | -2.8175E-04 | -6.44104E-06 | 3.80085E-07 | -2.73024E-08 |
| 14 | -45.4734 | -2.90735E-04 | -1.54413E-05 | 1.3878E-06 | -3.65759E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.71 | mm | 0.0148 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.97 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 10.66 | mm | 0.0426 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.98 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 23.15 | mm | 0.0926 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.5 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.48753): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 0.343468): printed BF 0.40 against paraxial 0.343 from the
  rounded tele spacings; lens file matches the table.
