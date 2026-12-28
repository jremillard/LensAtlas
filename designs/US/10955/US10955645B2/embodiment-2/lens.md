# Camera lens, 10 elements, 8.472 mm, f/2.8

- lens: US10955645B2/embodiment-2
- source: US10955645B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.472
- f_number: 2.8
- half_field_deg: 44.29
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Wide-angle lens assembly". It
has 10 elements and 4 aspheric surfaces. The focal length is 8.472 mm at f/2.8, with a half field of
44.29 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.286 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.251 | 0.8 | 1.68 / 31.4 | element 1 |
| 2 | 7.71 | 1.929 | air |  |
| 3 | 10.647 | 0.8 | 1.535 / 55.7 | element 2, asphere |
| 4 | 6.204 | 7.466 | air | asphere |
| 5 | -11.582 | 2.934 | 1.487 / 70.4 | element 3 |
| 6 | -24.733 | 0.5 | air |  |
| 7 | 30.698 | 2.817 | 1.744 / 44.9 | element 4 |
| 8 | -42.4 | 1.332 | air |  |
| 9 | 14.92 | 4.089 | 1.744 / 44.9 | element 5 |
| 10 | -14.92 | 1.072 | 1.619 / 36.5 | element 6 |
| 11 | 22.998 | 1.417 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 26.457 | 1.589 | 1.616 / 60.6 | element 7 |
| 14 | -89.929 | 0.5 | air |  |
| 15 | 13.823 | 3.989 | 1.557 / 64.1 | element 8 |
| 16 | -7.053 | 0.8 | 1.755 / 27.6 | element 9 |
| 17 | 13.36 | 0.5 | air |  |
| 18 | 18.824 | 2.046 | 1.535 / 55.7 | element 10, asphere |
| 19 | -27.161 | 2 | air | asphere |
| 20 | infinity | 0.84 | 1.517 / 64.2 |  |
| 21 | infinity | 4.5 | air |  |
| 22 | infinity | 0.5 | 1.517 / 64.2 |  |
| 23 | infinity | 1.08 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0.80072 | 3.4056E-06 | -8.8957E-07 | 1.0823E-08 |
| 4 | -0.20624 | 4.0646E-05 | -2.2767E-06 | 2.4602E-07 |
| 18 | -10.496 | -1.1143E-04 | 3.933E-06 | -1.8848E-07 |
| 19 | 0 | 1.1815E-04 | 3.8633E-05 | -7.9393E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.472 | mm | 0.0339 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  focal length.
