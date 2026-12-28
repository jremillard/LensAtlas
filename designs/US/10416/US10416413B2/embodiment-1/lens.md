# Miniature camera lens, 6 elements, 4.465 mm, f/2.2

- lens: US10416413B2/embodiment-1
- source: US10416413B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.465
- f_number: 2.2
- half_field_deg: 40.94
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.465 mm at f/2.2, with a half field of
40.94 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.94 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.924 | 0.477 | 1.713 / 53.87 | 1 in the patent, element 1, asphere |
| 3 | 6.731 | 0.048 | air | 2 in the patent, asphere |
| 4 | 6.846 | 0.268 | 1.6448 / 22.44 | 3 in the patent, element 2, asphere |
| 5 | 3.155 | 0.395 | air | 4 in the patent, asphere |
| 6 | -21.974 | 0.732 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -5.061 | 0.296 | air | 6 in the patent, asphere |
| 8 | -4.314 | 0.322 | 1.7174 / 29.52 | 7 in the patent, element 4, asphere |
| 9 | -11.348 | 0.334 | air | 8 in the patent, asphere |
| 10 | 3.422 | 0.555 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -9.419 | 0.824 | air | 10 in the patent, asphere |
| 12 | -1.421 | 0.27 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | -8.853 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.152 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.42127 | 3.5262E-03 | -4.7376E-03 | -1.7596E-02 | 1.6781E-03 | -9.1079E-03 | 4.8191E-03 | -7.5956E-03 |
| 3 | 14.174 | -1.2939E-01 | 9.0921E-02 | -3.4313E-02 | -3.3589E-02 | 7.6289E-03 | 4.5401E-03 | -3.063E-03 |
| 4 | 29.959 | -1.5523E-01 | 1.8881E-01 | -5.6314E-02 | -2.5944E-02 | 7.7607E-03 | 1.1472E-02 | -5.5843E-03 |
| 5 | 5.5457 | -3.3081E-02 | 7.233E-02 | -2.7475E-02 | 2.0029E-02 | -3.1726E-02 | 4.3833E-02 | -1.9446E-02 |
| 6 | 0 | -6.3012E-02 | -1.1827E-02 | -1.6059E-02 | -1.3325E-02 | 3.4069E-02 | -1.8319E-02 | 1.9268E-02 |
| 7 | -30.383 | -7.2391E-02 | -1.9047E-02 | 9.4718E-03 | 6.225E-03 | -1.2977E-02 | 9.3967E-03 | -1.1523E-03 |
| 8 | -41.046 | -1.3038E-01 | 7.1095E-02 | -1.3758E-02 | -2.5754E-04 | 2.5176E-03 | -1.274E-03 | 1.1749E-04 |
| 9 | -42.024 | -1.2041E-01 | 5.9589E-02 | -1.3191E-03 | -2.1521E-03 | -3.2448E-04 | 1.1469E-04 | -5.9848E-07 |
| 10 | -4.4647 | -6.5021E-02 | 4.4961E-03 | 2.0401E-05 | -9.7391E-04 | 5.8531E-04 | -1.9173E-04 | 2.1086E-05 |
| 11 | 0 | 3.2401E-02 | -2.9936E-02 | 9.0799E-03 | -1.5856E-03 | 1.6778E-04 | -1.6873E-05 | 1.0842E-06 |
| 12 | -1.7142 | 2.2126E-02 | -1.5695E-02 | 5.8182E-03 | -9.9022E-04 | 8.9644E-05 | -4.2327E-06 | 8.36E-08 |
| 13 | -17.491 | 4.6356E-03 | -8.3202E-03 | 2.6509E-03 | -5.1177E-04 | 5.2722E-05 | -2.6555E-06 | 5.9615E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.465 | mm | 0.0179 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.94 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
