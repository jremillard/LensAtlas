# Camera lens, 12 elements, 14.43 mm, f/1.29

- lens: US9958653B2/example-14
- source: US9958653B2
- example: Example 14, TABLE-US-00014 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.43
- f_number: 1.29
- half_field_deg: 41.38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Imaging optical system and optical apparatus
including the same". It has 12 elements and 6 aspheric surfaces. The focal length is 14.43 mm at
f/1.29, with a half field of 41.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.461 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 17.06 | 4 | air |  |
| 3 | 24.648 | 1.5 | 1.497 / 81.61 | element 2, asphere |
| 4 | 15.578 | 2.77 | air | asphere |
| 5 | 28.855 | 5.84 | 2.001 / 29.14 | element 3 |
| 6 | -68.444 | 1.01 | 1.51633 / 64.14 | element 4 |
| 7 | 14.314 | 8.87 | air |  |
| 8 | -19.049 | 1.2 | 1.85478 / 24.8 | element 5 |
| 9 | 21.984 | 6.04 | 1.72916 / 54.68 | element 6 |
| 10 | -30.416 | 1.4 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 90.026 | 5.97 | 2.001 / 29.14 | element 7 |
| 13 | -30.555 | 0.4 | air |  |
| 14 | 28.214 | 8.26 | 1.497 / 81.61 | element 8 |
| 15 | -24.399 | 1.2 | 2.001 / 29.14 | element 9 |
| 16 | -96.064 | 2.1 | air |  |
| 17 | 80.276 | 1.2 | 1.88202 / 37.22 | element 10, asphere |
| 18 | 25.036 | 7.85 | air | asphere |
| 19 | 31.198 | 7.41 | 1.59201 / 67.02 | element 11, asphere |
| 20 | -19.644 | 2.1 | air | asphere |
| 21 | -73.364 | 1.5 | 1.85478 / 24.8 | element 12 |
| 22 | -233.212 | 11.19 | air |  |
| 23 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.89045E-05 | -2.89706E-07 | 5.7579E-10 |
| 4 | 0 | 1.02371E-05 | -3.76732E-07 | 2.44918E-10 |
| 17 | 0 | 2.64635E-05 | -3.91852E-08 | 9.64945E-11 |
| 18 | 0 | 3.16821E-05 | -1.05829E-08 | 7.52656E-12 |
| 19 | 0 | -8.36939E-06 | 2.75938E-08 | -2.50887E-11 |
| 20 | 0 | 4.45445E-05 | -4.44198E-08 | 2.03637E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.43 | mm | 0.0577 | printed | TABLE-US-00014 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.38 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
