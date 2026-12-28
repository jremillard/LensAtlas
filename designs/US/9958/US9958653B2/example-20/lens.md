# Camera lens, 13 elements, 14.43 mm, f/1.29

- lens: US9958653B2/example-20
- source: US9958653B2
- example: Example 20, TABLE-US-00020 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.43
- f_number: 1.29
- half_field_deg: 41.42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Imaging optical system and optical apparatus
including the same". It has 13 elements and 6 aspheric surfaces. The focal length is 14.43 mm at
f/1.29, with a half field of 41.42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.021 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 17.089 | 4 | air |  |
| 3 | 25.009 | 1.5 | 1.497 / 81.61 | element 2, asphere |
| 4 | 14.482 | 3.93 | air | asphere |
| 5 | 36.203 | 1.5 | 1.497 / 81.61 | element 3 |
| 6 | 29.038 | 5.1 | 2.001 / 29.14 | element 4 |
| 7 | -64.681 | 1 | 1.72916 / 54.68 | element 5 |
| 8 | 18.777 | 8.1 | air |  |
| 9 | -15.448 | 1.2 | 1.85478 / 24.8 | element 6 |
| 10 | 60.925 | 5.6 | 1.72916 / 54.68 | element 7 |
| 11 | -24.189 | 0.4 | air |  |
| 12 | 161.297 | 5.43 | 2.001 / 29.14 | element 8 |
| 13 | -30.08 | 0.4 | air |  |
| 14 | 35.296 | 7.27 | 1.72916 / 54.68 | element 9 |
| 15 | -23.379 | 1.2 | 2.001 / 29.14 | element 10 |
| 16 | -208.117 | 1 | air |  |
| 17 | infinity | 4.1 | air | stop |
| 18 | 58.508 | 1.2 | 1.88202 / 37.22 | element 11, asphere |
| 19 | 21.535 | 7.87 | air | asphere |
| 20 | 24.696 | 7.37 | 1.497 / 81.61 | element 12, asphere |
| 21 | -18.101 | 2.1 | air | asphere |
| 22 | -362.491 | 1.5 | 1.85478 / 24.8 | element 13 |
| 23 | 416.627 | 11.64 | air |  |
| 24 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.42673E-05 | -2.24438E-07 | 5.04218E-10 |
| 4 | 0 | 6.33957E-06 | -3.06182E-07 | -2.98886E-11 |
| 18 | 0 | -7.37564E-07 | 9.60938E-08 | -5.21069E-10 |
| 19 | 0 | 1.50414E-06 | 1.34443E-07 | -7.72431E-10 |
| 20 | 0 | -2.05785E-05 | 3.65249E-08 | -6.84573E-11 |
| 21 | 0 | 4.62016E-05 | -5.24478E-08 | 3.27114E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.43 | mm | 0.0577 | printed | TABLE-US-00020 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.42 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
