# Projection lens, 6 elements, 16.557 mm, f/1.440

- lens: US12298596B2/example-7
- source: US12298596B2
- example: Example 7, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 16.557
- f_number: 1.440
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by SEIKO EPSON CORPORATION from the patent "Optical system and projector". It has
6 elements and 4 aspheric surfaces. The focal length is 16.557 mm at f/1.440.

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
| 2 | -70.5 | 2 | 1.5251 / 56.3 | element 1, asphere |
| 3 | 12.1 | 11.23631 | air | asphere |
| 4 | infinity | 6.77 | air | |
| 5 | 59.87 | 5.301 | 1.7859 / 44.2 | element 2 |
| 6 | -40.02 | 19.69332 | air | |
| 7 | infinity | 3.528 | air | stop |
| 8 | 500 | 6.784 | 1.4875 / 70.2 | element 3 |
| 9 | -16.73 | 2 | 1.8467 / 23.8 | element 4 |
| 10 | -187.81 | 8.953 | air | |
| 11 | 76.26 | 8.5 | 1.5163 / 64.1 | element 5 |
| 12 | -27.94 | 0.1 | air | |
| 13 | 75.72 | 4.655 | 1.5251 / 56.3 | element 6, asphere |
| 14 | -52.99 | 5 | air | asphere |
| 15 | infinity | 0.00019 | air | |
| 16 | infinity | 24.5 | 1.5168 / 64.2 | |
| 17 | infinity | 5.84318 | air | |
| 18 | infinity | -0.03 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 4.67946E-05 | -6.31374E-07 | 3.68872E-09 | -3.04954E-12 | -8.57749E-14 | 4.32472E-16 | -6.28640E-19 |
| 3 | -4.14478E-01 | 1.92928E-05 | -4.48132E-07 | -8.94763E-09 | 2.12877E-10 | -2.05908E-12 | 9.32012E-15 | -1.58058E-17 |
| 13 | 0 | -1.73053E-05 | 6.71173E-08 | -1.46541E-09 | 1.50715E-11 | -1.19267E-13 | 4.73305E-16 | -7.88595E-19 |
| 14 | 0 | -6.84077E-06 | 1.86294E-07 | -2.64110E-09 | 1.86590E-11 | -9.57962E-14 | 2.78992E-16 | -3.76813E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.557 | mm | 0.0662 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
