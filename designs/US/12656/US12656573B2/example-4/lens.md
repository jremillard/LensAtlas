# Camera lens, 7 elements, 12.4 mm, f/1.2

- lens: US12656573B2/example-4
- source: US12656573B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.4
- f_number: 1.2
- half_field_deg: 32.83
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "System and image capturing apparatus
including the same". It has 7 elements and 4 aspheric surfaces. The focal length is 12.4 mm at
f/1.2, with a half field of 32.83 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.83 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.868 | 1 | 1.56732 / 42.8 | element 1 |
| 2 | 50.002 | 0.36 | air |  |
| 3 | 12.482 | 1.5 | 2.001 / 29.1 | element 2 |
| 4 | 22.261 | 1.76 | air |  |
| 5 | infinity | -0.81 | air | stop |
| 6 | 13.699 | 2.63 | 1.76802 / 49.2 | element 3, asphere |
| 7 | -38.118 | 0.1 | air | asphere |
| 8 | 17.204 | 3.11 | 1.497 / 81.5 | element 4 |
| 9 | -16.333 | 0.46 | 1.89286 / 20.4 | element 5 |
| 10 | 14 | 0.49 | air |  |
| 11 | 18.318 | 3.8 | 2.001 / 29.1 | element 6 |
| 12 | -22.325 | 4.22 | air |  |
| 13 | -19.695 | 1.2 | 1.5311 / 55.9 | element 7, asphere |
| 14 | 16.255 | 0.97 | air | asphere |
| 15 | infinity | 1 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.54601E-04 | 7.86515E-07 | -4.25057E-08 | 0 | 0 |
| 7 | 0 | 9.17321E-05 | 4.92069E-08 | -2.57543E-08 | 0 | 0 |
| 13 | 0 | -3.60228E-03 | 1.48933E-04 | -5.68173E-06 | 1.33854E-07 | -1.40815E-09 |
| 14 | 0 | -2.44186E-03 | 9.07676E-05 | -2.27946E-06 | 3.20157E-08 | -1.96449E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.4 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.08 | mm | 0.00832 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.83 deg | 8 | mm | 0.16 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf` (calculated 2.0702): rounding in the patent data; the table gives the
  printed BF to its image plane, the paraxial focus is about 0.01 mm short of it.
- **Doubtful value** `ih` (calculated 7.43043): the printed height is that without distortion.
