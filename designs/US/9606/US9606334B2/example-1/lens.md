# Wide-angle lens, 7 elements, 2.314 mm, f/2.1

- lens: US9606334B2/example-1
- source: US9606334B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.314
- f_number: 2.1
- half_field_deg: 53.75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Wide angle lens and imaging apparatus".
It has 7 elements and 4 aspheric surfaces. The focal length is 2.314 mm at f/2.1, with a half field
of 53.75 degrees.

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
- Half field: 53.7485 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.6292 | 1 | 1.50956 / 56.5 | element 1 |
| 2 | 2.6725 | 1.3 | air | asphere |
| 3 | 9.6292 | 1 | 1.50956 / 56.5 | element 2 |
| 4 | 2.6725 | 1.3 | air | asphere |
| 5 | -7.6693 | 2.5 | 1.50596 / 56.5 | element 3 |
| 6 | -5.6728 | 0.45 | air |  |
| 7 | 3.8962 | 0.75 | 1.85026 / 32.3 | element 4 |
| 8 | 2.7669 | 0.1 | air |  |
| 9 | 3.3088 | 2.87 | 1.50956 / 56.5 | element 5, asphere |
| 10 | -4.3181 | 0.1 | air | asphere |
| 11 | infinity | 0.92 | air | stop |
| 12 | 8.784 | 2.3 | 1.804 / 46.6 | element 6 |
| 13 | -3.3405 | 0.18 | air |  |
| 14 | -2.9194 | 1 | 1.92286 / 18.9 | element 7 |
| 15 | -15.4653 | 0.2 | air |  |
| 16 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 17 | infinity | 1.73 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.209 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.87279E-04 | 3.97431E-08 | 1.00975E-12 | 1.89295E-17 | 2.8291E-22 |
| 4 | 0 | 2.87279E-04 | 3.97431E-08 | 1.00975E-12 | 1.89295E-17 | 2.8291E-22 |
| 9 | 0 | -6.63574E-04 | 1.26971E-09 | 5.56467E-14 | 4.83322E-19 | 0 |
| 10 | 0 | 9.57566E-04 | 3.78546E-09 | -4.77653E-15 | -1.4872E-19 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.314 | mm | 0.00926 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.667 | mm | 0.0107 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Surface 4 has the same numbers as surface 2, because element 2 is a copy of element 1.
