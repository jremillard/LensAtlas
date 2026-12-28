# Camera lens, 4 elements, 6.37 mm, f/2.6

- lens: US10295799B2/example-15
- source: US10295799B2
- example: Example 15, TABLE-US-00029 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.37
- f_number: 2.6
- half_field_deg: 29.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD. from the patent "Imaging lens and
imaging apparatus". It has 4 elements and 4 aspheric surfaces. The focal length is 6.37 mm at f/2.6,
with a half field of 29.5 degrees.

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
- Half field: 29.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.5 | 2.6 | 1.804 / 46.58 | element 1 |
| 2 | infinity | 0.4 | air |  |
| 3 | -4.0654 | 0.8 | 1.6336 / 23.61 | element 2, asphere |
| 4 | 6.1107 | 0.5363 | air | asphere |
| 5 | infinity | 0.45 | air | stop |
| 6 | 35.9379 | 2.1066 | 1.53114 / 55.44 | element 3, asphere |
| 7 | -3.5571 | 0.2 | air | asphere |
| 8 | 8.9245 | 1.8 | 1.804 / 46.58 | element 4 |
| 9 | infinity | 0.1846 | air |  |
| 10 | infinity | 1 | 1.5168 / 64.2 |  |
| 11 | infinity | 5.8646 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 3 | -1 | 2.2741981E-03 | 1.3529127E-03 | 1.8968717E-03 | -2.9727994E-04 | -8.6087094E-05 | -1.1924552E-05 |
| 4 | -1 | 2.3867273E-02 | -1.0770269E-01 | 2.535741E-01 | -2.8950542E-01 | 1.6643583E-01 | -3.7435977E-02 |
| 6 | -1 | -9.3656196E-03 | 4.6123315E-02 | -9.8889895E-02 | 9.2352661E-02 | -4.1509573E-02 | 7.4171151E-03 |
| 7 | -1 | -5.4272634E-04 | -4.5619504E-03 | 1.4836479E-03 | -1.4363318E-03 | 2.8801713E-04 | -1.7782189E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.37 | mm | 0.0255 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
