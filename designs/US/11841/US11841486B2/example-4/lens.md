# Camera lens, 12 elements, 48.495 mm, f/1.03

- lens: US11841486B2/example-4
- source: US11841486B2
- example: Example 4, TABLE-US-00013 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.495
- f_number: 1.03
- half_field_deg: 16.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
12 elements and 2 aspheric surfaces. The focal length is 48.495 mm at f/1.03, with a half field of
16.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -184.15927 | 2.4 | 1.8 / 29.84 | element 1 |
| 2 | 62.61647 | 4.878 | air |  |
| 3 | 98.51388 | 6.313 | 1.98613 / 16.48 | element 2 |
| 4 | 4034.13252 | 1.1 | air |  |
| 5 | 63.34975 | 10.2 | 1.59282 / 68.62 | element 3 |
| 6 | -296.07052 | 0.2 | air |  |
| 7 | 44.03004 | 10.25 | 1.59282 / 68.62 | element 4 |
| 8 | 795.08982 | 0.2 | air |  |
| 9 | 34.85519 | 7.91 | 1.8707 / 40.73 | element 5 |
| 10 | 121.35104 | 1.5 | 1.89286 / 20.36 | element 6 |
| 11 | 41.54155 | 2.5 | air |  |
| 12 | 103.4707 | 1.5 | 1.85896 / 22.73 | element 7 |
| 13 | 22.43821 | 7 | air |  |
| 14 | infinity | 10.1 | air | stop |
| 15 | -23.29314 | 1.11 | 1.5927 / 35.31 | element 8 |
| 16 | 23.13973 | 7.642 | 1.883 / 39.22 | element 9 |
| 17 | -49.13842 | 0.5 | air |  |
| 18 | -31.45625 | 2.2 | 1.68948 / 31.02 | element 10, asphere |
| 19 | -35.4424 | 0.1 | air | asphere |
| 20 | 57.70265 | 8.669 | 1.883 / 39.22 | element 11 |
| 21 | -29.44571 | 1.21 | 1.5927 / 35.31 | element 12 |
| 22 | 455.30805 | 14.402 | air |  |
| 23 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 18 | 0 | -4.1880254E-05 | 2.2277957E-05 | -1.0486644E-06 | -6.07747E-07 | 6.5534778E-08 | 9.8049532E-09 | -1.386658E-09 |
| 19 | 0 | -1.8080969E-05 | 1.7658879E-05 | -1.2728716E-06 | -2.8821944E-07 | 3.8775713E-08 | 3.299597E-09 | -5.0968526E-10 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 18 | -9.2054942E-11 | 1.618489E-11 | 4.5994752E-13 | -1.1024413E-13 | -7.7379704E-16 | 4.208562E-16 | -2.3252064E-18 |
| 19 | -2.6981943E-11 | 3.7414083E-12 | 1.6196819E-13 | -1.4531348E-14 | -6.8886559E-16 | 1.7953337E-17 | 1.8140969E-18 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 18 | -7.7399797E-19 | 8.456707E-21 | 4.099144E-22 |
| 19 | 5.597023E-20 | -2.1514981E-21 | -1.5749796E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.495 | mm | 0.194 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
