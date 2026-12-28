# Camera lens, 11 elements, 16.39 mm, f/2.85

- lens: US11137584B2/example-2
- source: US11137584B2
- example: Example 2, TABLE-US-00005 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.39
- f_number: 2.85
- half_field_deg: 44.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 4 aspheric surfaces. The focal length is 16.39 mm at f/2.85, with a half field of
44.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.306 | 1 | 1.53172 / 48.84 | element 1 |
| 2 | 9.32 | 5.08 | air |  |
| 3 | 18.018 | 1.99 | 1.4139 / 100.82 | element 2, asphere |
| 4 | 13.394 | 5.64 | air | asphere |
| 5 | 21.065 | 1.79 | 1.717 / 47.93 | element 3 |
| 6 | 59.758 | 2.49 | air |  |
| 7 | infinity | 1.87 | air | stop |
| 8 | 28.604 | 2.57 | 2.00069 / 25.46 | element 4 |
| 9 | -14.499 | 0.88 | 1.72047 / 34.71 | element 5 |
| 10 | 31.075 | 0.73 | air |  |
| 11 | -42.495 | 2.04 | 1.58313 / 59.38 | element 6, asphere |
| 12 | -13.722 | 0.21 | air | asphere |
| 13 | -12.324 | 0.87 | 1.80518 / 25.42 | element 7 |
| 14 | 16.921 | 5.77 | 1.6516 / 58.55 | element 8 |
| 15 | -12.943 | 3.16 | air |  |
| 16 | 179.998 | 0.99 | 1.816 / 46.62 | element 9 |
| 17 | 80.003 | 3.35 | 1.741 / 52.64 | element 10 |
| 18 | -29.922 | 4.02 | air |  |
| 19 | -22.44 | 1.59 | 1.80518 / 25.42 | element 11 |
| 20 | -55.821 | 11.32 | air |  |
| 21 | infinity | 2.85 | 1.51633 / 64.14 |  |
| 22 | infinity | 1.09 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.220227E-04 | -1.4706841E-07 | 1.5829965E-08 | 1.3458109E-11 |
| 4 | 0 | 8.1987425E-05 | -1.1351536E-06 | 4.0398201E-08 | -3.9379522E-10 |
| 11 | 0 | -5.9910307E-05 | -2.7105663E-06 | 1.4008559E-07 | -2.4029773E-09 |
| 12 | 0 | 7.1685548E-05 | -1.8161585E-06 | 8.7357737E-08 | -1.3148164E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.39 | mm | 0.0656 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 14.29 | mm | 0.0572 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
