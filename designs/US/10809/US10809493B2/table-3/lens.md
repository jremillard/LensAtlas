# Wide-angle lens, 5 elements, 5.05 mm, f/1.8

- lens: US10809493B2/table-3
- source: US10809493B2
- example: Table 3, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.05
- f_number: 1.8
- half_field_deg: 53
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Rays Optics Inc. from the patent "Optical lens". It has 5 elements and 4
aspheric surfaces. The focal length is 5.05 mm at f/1.8, with a half field of 53 degrees.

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
- Half field: 53.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.359 | 2.423 | 1.814 / 40.29 | element 1, asphere |
| 2 | 1.879 | 3.244 | air | asphere |
| 3 | 12.43 | 4.736 | 1.702 / 55.527 | element 2 |
| 4 | -6.954 | 0.7 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 4.451 | 3.15 | 1.5 / 81.607 | element 3 |
| 7 | -6.803 | 0.25 | air |  |
| 8 | -5.983 | 0.5 | 1.823 / 22.76 | element 4 |
| 9 | 14.646 | 0.566 | air |  |
| 10 | 7.164 | 2.062 | 1.696 / 52.75 | element 5, asphere |
| 11 | infinity | 2.241 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.59 | -2.582E-03 | -1.899E-04 | -2.499E-06 | 1.096E-06 | -4.849E-08 | 6.916E-10 |
| 2 | -0.72 | -8.786E-03 | -1.544E-03 | 1.963E-04 | -1.012E-05 | 2.931E-08 | -4.138E-12 |
| 10 | 0 | -2.88E-03 | -9.555E-05 | 1.485E-05 | -4.222E-06 | 1.604E-16 | 3.511E-19 |
| 11 | 0 | -3.95E-03 | 3.398E-04 | -4.031E-05 | 8.717E-07 | 4.31E-16 | -5.39E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.05 | mm | 0.0202 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
