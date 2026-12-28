# Camera lens, 9 elements, 48.57 mm, f/3.6

- lens: US11442245B2/example-3
- source: US11442245B2
- example: Example 3, TABLE-US-00009 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.57
- f_number: 3.6
- half_field_deg: 29.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 2 aspheric surfaces. The focal length is 48.57 mm at f/3.6, with a half field of 29.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.722 | 1.02 | 1.64769 / 33.79 | element 1 |
| 2 | 14.54 | 2.7 | 1.83481 / 42.74 | element 2 |
| 3 | 87.028 | 2.16 | air |  |
| 4 | infinity | 6.5 | air | stop |
| 5 | -29.348 | 1.01 | 1.62588 / 35.7 | element 3 |
| 6 | 22.628 | 3.64 | 1.883 / 40.76 | element 4 |
| 7 | -32.956 | 1.32 | air |  |
| 8 | -17.604 | 1.28 | 1.51742 / 52.43 | element 5 |
| 9 | 52.479 | 5.06 | 1.60311 / 60.64 | element 6 |
| 10 | -19.273 | 2.15 | air |  |
| 11 | -22.071 | 1.61 | 1.774 / 49.6 | element 7, asphere |
| 12 | -24.835 | 4.51 | air | asphere |
| 13 | -23.152 | 1 | 1.80518 / 25.42 | element 8 |
| 14 | -90.743 | 4.07 | air |  |
| 15 | infinity | 4.29 | 2.0509 / 26.94 | element 9 |
| 16 | -71.873 | 18.77 | air |  |
| 17 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 18 | infinity | 1.071297 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0 | 6.4943249E-05 | -1.1316437E-05 | 1.0562362E-06 | 4.8187085E-08 | -4.6652975E-09 | -3.6812189E-10 | -1.6814738E-11 |
| 12 | 0 | 8.8316681E-05 | -1.4934527E-05 | 1.7065143E-06 | 1.218642E-08 | -5.9791746E-09 | -3.7924329E-10 | 8.3620621E-12 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 11 | 2.0048613E-12 | 1.8249796E-13 | 4.42727E-15 | -2.8190079E-16 | 1.0453267E-16 | -1.6007201E-17 | -3.0480296E-18 |
| 12 | 2.0028923E-12 | 2.1356201E-13 | 5.5988897E-15 | -8.752858E-16 | -1.644287E-16 | -5.4791889E-18 | -2.7245624E-20 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 11 | 3.8315701E-19 | -8.8242004E-21 | -4.4275403E-23 |
| 12 | -1.6842696E-20 | 2.6378867E-20 | -1.4787612E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.57 | mm | 0.194 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 21.72 | mm | 0.0869 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
