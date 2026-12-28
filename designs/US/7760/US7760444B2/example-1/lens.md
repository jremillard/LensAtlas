# Camera lens, 4 elements, 3.963 mm, f/1.8

- lens: US7760444B2/example-1
- source: US7760444B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.963
- f_number: 1.8
- half_field_deg: 32.38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Imaging optical system and image pickup
apparatus using the same". It has 4 elements and 2 aspheric surfaces. The focal length is 3.963 mm
at f/1.8, with a half field of 32.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.537 | 0.8406 | 1.48749 / 70.23 | element 1 |
| 2 | 4.0797 | 7.1198 | air |  |
| 3 | infinity | 0.1012 | air | stop |
| 4 | 5.9428 | 3.3279 | 1.804 / 46.57 | element 2 |
| 5 | -10.2399 | 1.2726 | air |  |
| 6 | -4.3138 | 0.6348 | 1.84666 / 23.78 | element 3 |
| 7 | 10.7466 | 0.2896 | air |  |
| 8 | 4.7716 | 2.8497 | 1.7432 / 49.34 | element 4, asphere |
| 9 | -5.498 | 4.1442 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -4.1504 | 3.3499E-03 | -3.2612E-05 | 2.807E-05 | -1.3467E-06 |
| 9 | -6.247 | -9.5526E-05 | 2.3083E-04 | 4.0406E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.963 | mm | 0.0159 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.38 deg | 2.545 | mm | 0.0509 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih` (calculated 2.29): the printed height is that without distortion.
