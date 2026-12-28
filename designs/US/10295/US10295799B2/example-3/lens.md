# Camera lens, 4 elements, 7.94 mm, f/1.8

- lens: US10295799B2/example-3
- source: US10295799B2
- example: Example 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.94
- f_number: 1.8
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD. from the patent "Imaging lens and
imaging apparatus". It has 4 elements and 5 aspheric surfaces. The focal length is 7.94 mm at f/1.8,
with a half field of 21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.2875 | 3.3 | 1.90366 / 31.31 | element 1 |
| 2 | infinity | 0.46 | air |  |
| 3 | -3.9756 | 0.8 | 1.6336 / 23.61 | element 2, asphere |
| 4 | 3.3376 | 0.4 | air | asphere |
| 5 | infinity | 0.15 | air | stop |
| 6 | 5.2917 | 2.8 | 1.53114 / 55.44 | element 3, asphere |
| 7 | -7.524 | 0.2 | air | asphere |
| 8 | 4.2916 | 2.3 | 1.53114 / 55.44 | element 4, asphere |
| 9 | infinity | 0.05 | air |  |
| 10 | infinity | 1 | 1.5168 / 64.2 |  |
| 11 | infinity | 3.7346 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 9.6062352E-03 | -2.050126E-04 | 0 |
| 4 | 0 | -2.0353103E-03 | 1.4977116E-03 | 0 |
| 6 | 0 | -2.6173672E-03 | 2.1443417E-04 | 1.327489E-04 |
| 7 | 0 | -1.1121173E-03 | -6.6522439E-04 | 8.0252536E-05 |
| 8 | 0 | -3.2497701E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.94 | mm | 0.0318 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
