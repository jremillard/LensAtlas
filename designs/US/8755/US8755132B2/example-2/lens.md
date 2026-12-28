# Camera lens, 6 elements, 20.38 mm, f/2.9

- lens: US8755132B2/example-2
- source: US8755132B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.38
- f_number: 2.9
- half_field_deg: 31.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Wide angle optical system and image pickup
apparatus using the same". It has 6 elements and 2 aspheric surfaces. The focal length is 20.38 mm
at f/2.9, with a half field of 31.9 degrees.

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
- Half field: 31.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 525.076 | 0.821 | 1.48749 / 70.23 | element 1 |
| 2 | 10.552 | 0.736 | air |  |
| 3 | 14.675 | 2.914 | 1.834 / 37.16 | element 2 |
| 4 | -21.039 | 0.675 | 1.60342 / 38.03 | element 3 |
| 5 | 42.99 | 1.55 | air |  |
| 6 | infinity | 4.299 | air | stop |
| 7 | -8.961 | 0.986 | 1.75211 / 25.05 | element 4 |
| 8 | 58.864 | 4.569 | 1.72916 / 54.68 | element 5 |
| 9 | -10.914 | 0.35 | air |  |
| 10 | 46.796 | 2.709 | 1.8061 / 40.88 | element 6, asphere |
| 11 | -43.958 | 19.237 | air | asphere |
| 12 | infinity | 4.082 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | -7.9145 | 6.2247E-06 | 1.9482E-07 | 2.0449E-09 |
| 11 | -5.5456 | 3.5673E-06 | 1.2038E-07 | 3.2051E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.38 | mm | 0.0815 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
