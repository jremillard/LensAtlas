# Zoom lens, 8 elements, 4.562 to 21.842 mm, f/2.92 to 6.27

- lens: US8004772B2/table-5
- source: US8004772B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.562 to 21.842
- f_number: 2.92 to 6.27
- half_field_deg: 43.77 to 9.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 6 aspheric surfaces. The focal length is 4.562 to 21.842 mm at f/2.92 to 6.27,
with a half field of 43.77 to 9.72 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.5625 | 2.91681 | 43.7744 | 13.9363 | 2.4243 | 3.5716 | 0.420937 |
| 2 | 10.3339 | 4.41216 | 20.6796 | 2.2741 | 4.3279 | 6.9303 | 0.408019 |
| 3 | 21.8419 | 6.27025 | 9.7181 | 0.2 | 21.6993 | 2.5455 | 0.39128 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.716 | 1.06 | 1.85976 / 40.6 | element 1 |
| 2 | 5.025 | 1.732 | air | asphere |
| 3 | 8.105 | 1.98 | 1.99537 / 20.7 | element 2, asphere |
| 4 | 15.413 | d4 | air |  |
| 5 | 4.679 | 1.55 | 1.80434 / 40.8 | element 3 |
| 6 | 20.06 | 0.15 | air |  |
| 7 | 17.381 | 1.05 | 1.72916 / 54.7 | element 4 |
| 8 | -7.789 | 0.01 | 1.56732 / 42.8 | element 5 |
| 9 | -7.789 | 0.4 | 1.76182 / 26.6 | element 6 |
| 10 | 5.544 | 0.583 | air |  |
| 11 | 9.607 | 1.03 | 1.6968 / 55.5 | element 7, asphere |
| 12 | 24.771 | 0.4 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | 143.863 | 1.407 | 1.68863 / 52.8 | element 8, asphere |
| 15 | -14.997 | d15 | air | asphere |
| 16 | infinity | 0.28 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.72393 | 8.21522E-04 | 2.55266E-05 | -3.88679E-06 | 2.77924E-07 | -9.47533E-09 | 1.16437E-10 |
| 3 | 0 | -2.24219E-04 | 2.10672E-05 | -2.55993E-06 | 1.68943E-07 | -5.44312E-09 | 6.31627E-11 |
| 11 | 0 | -1.79281E-03 | -2.8224E-04 | 1.33862E-05 | 7.24137E-06 | 0 | 0 |
| 12 | 0 | 8.20695E-04 | -3.73734E-05 | -4.11489E-07 | 1.63224E-05 | 0 | 0 |
| 14 | 0 | -1.43793E-03 | 6.22989E-05 | -3.57284E-06 | 4.27742E-08 | 1.29183E-09 | 0 |
| 15 | 0 | -1.03151E-03 | -6.84282E-06 | 2.21877E-06 | -1.0248E-07 | 1.11563E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5625 | mm | 0.0182 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.42089 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.7744 deg, position 1 | 3.8 | mm | 0.076 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 10.3339 | mm | 0.0413 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.40791 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 21.8419 | mm | 0.0874 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.39091 | mm | 0.0109 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants.
- **Doubtful value** `ih_1` (calculated 3.71714): printed image height (constant for all positions)
  is the sensor half diagonal; at the wide-angle limit it does not match the printed half angle
  through the real distortion (positions 2 and 3 do match).
