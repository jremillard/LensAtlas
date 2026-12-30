# Projection lens, 6 elements, 16.451 mm, f/1.440

- lens: US12298596B2/example-4
- source: US12298596B2
- example: Example 4, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 16.451
- f_number: 1.440
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by SEIKO EPSON CORPORATION from the patent "Optical system and projector". It has
6 elements and 4 aspheric surfaces. The focal length is 16.451 mm at f/1.440.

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
| 2 | 57.54 | 2 | 1.5251 / 56.3 | element 1, asphere |
| 3 | 10.41 | 18.09031 | air | asphere |
| 4 | infinity | 13.713 | air | |
| 5 | 67.54 | 5 | 1.9037 / 31.3 | element 2 |
| 6 | -58.53 | 13.52032 | air | |
| 7 | infinity | 0.5 | air | stop |
| 8 | 36.98 | 6.261 | 1.497 / 81.5 | element 3 |
| 9 | -31.95 | 1 | 1.859 / 22.7 | element 4 |
| 10 | 33.83 | 4.204 | air | |
| 11 | -103.82 | 3.541 | 1.5251 / 56.3 | element 5, asphere |
| 12 | -26.06 | 6.852 | air | asphere |
| 13 | 176.92 | 5.369 | 1.6204 / 60.3 | element 6 |
| 14 | -26.13 | 5 | air | |
| 15 | infinity | 0.00019 | air | |
| 16 | infinity | 26.5 | 1.5168 / 64.2 | |
| 17 | infinity | 4.51118 | air | |
| 18 | infinity | -0.002 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.65860E+01 | 8.38590E-06 | -1.25255E-07 | 8.38134E-10 | -6.27076E-12 | 5.22779E-14 | -2.63751E-16 | 5.16949E-19 |
| 3 | -5.50533E-01 | -8.25846E-06 | -1.02974E-06 | 2.98989E-08 | -5.96851E-10 | 6.68429E-12 | -3.92311E-14 | 9.31637E-17 |
| 11 | 0 | -7.55976E-06 | -3.58349E-09 | 6.05734E-10 | -7.72729E-13 | -6.63075E-15 | 1.35560E-20 | -7.26887E-24 |
| 12 | 0 | 1.70243E-05 | 4.71389E-08 | 2.47509E-10 | 1.81113E-12 | -8.29220E-15 | -2.47331E-20 | -1.84534E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.451 | mm | 0.0658 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
