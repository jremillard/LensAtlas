# Projection lens, 6 elements, 16.519 mm, f/1.440

- lens: US12298596B2/example-6
- source: US12298596B2
- example: Example 6, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 16.519
- f_number: 1.440
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by SEIKO EPSON CORPORATION from the patent "Optical system and projector". It has
6 elements and 4 aspheric surfaces. The focal length is 16.519 mm at f/1.440.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1770 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | |
| 2 | 175.13 | 3.5 | 1.5251 / 56.3 | element 1, asphere |
| 3 | 11.55 | 16.91831 | air | asphere |
| 4 | infinity | 12.536 | air | |
| 5 | 37.17 | 6.022 | 1.8503 / 32.3 | element 2 |
| 6 | -106.01 | 6.02532 | air | |
| 7 | infinity | 3.528 | air | stop |
| 8 | 54.85 | 10.211 | 1.4875 / 70.2 | element 3 |
| 9 | -19.14 | 2 | 1.8467 / 23.8 | element 4 |
| 10 | 35.79 | 5.649 | air | |
| 11 | 43.61 | 7.782 | 1.5163 / 64.1 | element 5 |
| 12 | -27.61 | 0.1 | air | |
| 13 | 55.06 | 5.78 | 1.5251 / 56.3 | element 6, asphere |
| 14 | -60.09 | 5 | air | asphere |
| 15 | infinity | 0.00019 | air | |
| 16 | infinity | 24.5 | 1.5168 / 64.2 | |
| 17 | infinity | 5.84218 | air | |
| 18 | infinity | -0.023 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 4.00667E-05 | -5.13982E-07 | 3.32289E-09 | -4.53054E-12 | -7.66198E-14 | 4.46135E-16 | -7.46570E-19 |
| 3 | -6.07331E-01 | 4.69705E-05 | -4.51513E-07 | -6.76089E-09 | 2.07723E-10 | -2.15824E-12 | 9.84137E-15 | -1.57352E-17 |
| 13 | 0 | -2.08627E-05 | 7.53415E-08 | -2.00515E-09 | 1.56133E-11 | -1.09577E-13 | 4.80053E-16 | -9.38973E-19 |
| 14 | 0 | -7.93368E-06 | 1.26599E-07 | -2.67486E-09 | 1.88509E-11 | -9.24268E-14 | 2.90255E-16 | -4.56563E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.519 | mm | 0.0661 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
