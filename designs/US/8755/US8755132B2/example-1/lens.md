# Camera lens, 6 elements, 17.3 mm, f/2.9

- lens: US8755132B2/example-1
- source: US8755132B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.3
- f_number: 2.9
- half_field_deg: 36.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Wide angle optical system and image pickup
apparatus using the same". It has 6 elements and 2 aspheric surfaces. The focal length is 17.3 mm at
f/2.9, with a half field of 36.4 degrees.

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
- Half field: 36.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.585 | 0.932 | 1.48749 / 70.23 | element 1 |
| 2 | 9.004 | 2.478 | air |  |
| 3 | 18.088 | 3.046 | 1.834 / 37.16 | element 2 |
| 4 | -18.088 | 0.804 | 1.57501 / 41.5 | element 3 |
| 5 | 47.964 | 1.841 | air |  |
| 6 | infinity | 4.212 | air | stop |
| 7 | -10.211 | 0.752 | 1.75211 / 25.05 | element 4 |
| 8 | 35.401 | 4.899 | 1.72916 / 54.68 | element 5 |
| 9 | -10.81 | 0.15 | air |  |
| 10 | 44.588 | 3 | 1.8061 / 40.88 | element 6, asphere |
| 11 | -51.256 | 17.229 | air | asphere |
| 12 | infinity | 4.082 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | -13.0866 | -4.046E-06 | 9.8902E-08 | 1.4424E-11 |
| 11 | -8.3127 | -6.2139E-06 | 8.9444E-08 | 5.679E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.3 | mm | 0.0692 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
