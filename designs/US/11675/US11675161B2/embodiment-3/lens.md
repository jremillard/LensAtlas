# Telephoto lens, 5 elements, 30 mm, f/3

- lens: US11675161B2/embodiment-3
- source: US11675161B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30
- f_number: 3
- half_field_deg: 5.57
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 5
elements and 8 aspheric surfaces. The focal length is 30 mm at f/3, with a half field of 5.57
degrees.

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
- Half field: 5.57 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 8.541 | 4.6 | 1.544 / 56.04 | 1 in the patent, element 1, asphere |
| 3 | 28.992 | 4.5 | air | 2 in the patent, asphere |
| 4 | 42.568 | 2.6 | 1.5233 / 54.52 | 3 in the patent, element 2, asphere |
| 5 | -5.185 | 0 | air | 4 in the patent, asphere |
| 6 | -5.185 | 2.363 | 1.6614 / 20.41 | 5 in the patent, element 3, asphere |
| 7 | -18.373 | 0.75 | air | 6 in the patent, asphere |
| 8 | -18.019 | 2.62 | 1.5345 / 57.09 | 7 in the patent, element 4, conic |
| 9 | 5.88 | 3 | air | 8 in the patent, conic |
| 10 | 9.203 | 2.65 | 1.6614 / 20.41 | 9 in the patent, element 5, asphere |
| 11 | 38.987 | 6 | air | 10 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.26548 | 7.3301E-05 | 1.1891E-06 | 7.1539E-08 | -7.9572E-10 | 8.4492E-12 | 1.3235E-12 | 3.754E-15 |
| 3 | 32.421 | -8.4568E-05 | 1.3954E-06 | -4.4457E-08 | 4.5658E-09 | -6.0081E-11 | -1.8986E-11 | -1.2596E-14 |
| 4 | -199.99 | -2.2478E-04 | -1.0526E-05 | 1.9293E-06 | -7.1067E-08 | -2.4108E-09 | 3.9814E-11 | 7.4187E-12 |
| 5 | -0.099543 | 2.4252E-03 | -1.0743E-04 | 1.676E-06 | 5.5172E-07 | -4.3693E-09 | -1.3063E-09 | -9.3112E-11 |
| 6 | -0.099543 | 2.4252E-03 | -1.0743E-04 | 1.676E-06 | 5.5172E-07 | -4.3693E-09 | -1.3063E-09 | -9.3112E-11 |
| 7 | -5.6285 | 5.0647E-04 | -2.9629E-05 | 2.638E-06 | -1.6447E-08 | 3.4223E-09 | -6.2468E-10 | 8.9699E-13 |
| 8 | -43.35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | -0.68705 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | -2.5933 | -2.8722E-04 | -1.2526E-05 | 3.7596E-06 | -4.7981E-07 | 2.3049E-08 | 1.0072E-09 | -9.4856E-11 |
| 11 | -196.02 | -2.9638E-04 | -1.9819E-05 | -1.939E-06 | 5.9539E-07 | -4.916E-08 | -9.2062E-10 | 3.9352E-10 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.4694E-15 | 2.9984E-17 |
| 3 | 6.6827E-14 | -2.2921E-15 |
| 4 | 6.7467E-13 | -3.4875E-14 |
| 5 | 1.6741E-12 | 2.6123E-13 |
| 6 | 1.6741E-12 | 2.6123E-13 |
| 7 | -2.8814E-12 | 2.918E-13 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | -4.9857E-12 | 3.5674E-13 |
| 11 | -2.1141E-11 | 2.3239E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30 | mm | 0.12 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 5.57 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
