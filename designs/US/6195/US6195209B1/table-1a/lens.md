# Projection lens with small lateral color for a small panel, 13.5 mm, F/2.75, table 1A

- lens: US6195209B1/table-1a
- source: US6195209B1
- example: Table 1a, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 1
- object: finite
- focal_length_mm: 13.4862
- f_number: 2.75
- magnification: -0.0133
- object_field_mm: 1524
- wavelength_um: 0.5876
- reading: AI

## Description

A wide lens for projecting a small panel (liquid crystal or micromirrors) through a thick prism. The
light at the panel is telecentric. Glasses of unusual dispersion make the pictures of all colors
equally large. By U.S. Precision Lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name, or as index / Abbe number. The index is that at the d line (587.6
  nm), see below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 994.165 from surface 1.
- Stop: surface 6.
- Aperture: 10.159 mm diameter at the stop.
- Field: object heights up to 762.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.3714 | 5 | ACRYLIC | asphere |
| 2 | 10.6086 | 19.08902 | air | asphere |
| 3 | -34.1021 | 2 | S-FPL51 |  |
| 4 | 45.8791 | 4.5 | S-LAH60 |  |
| 5 | -45.8791 | 12.81672 | air |  |
| 6 | infinity | 15.63439 | air | stop |
| 7 | -403.8211 | 8 | S-FPL51 |  |
| 8 | -16.6819 | 2 | S-TIH4 |  |
| 9 | -40.3246 | 0.5 | air |  |
| 10 | 37.7035 | 10 | S-FPL51 |  |
| 11 | -37.7035 | 0.5 | air |  |
| 12 | -350 | 5 | ACRYLIC | asphere |
| 13 | -43.6995 | 1.92883 | air | asphere |
| 14 | infinity | 30 | BK7 |  |
| 15 | infinity | 2.75 | SIO2 |  |
| 16 | infinity | 4.55807 | air |  |

Index at 587.6 nm: ACRYLIC 1.49174, S-FPL51 1.49700, S-LAH60 1.83400, S-TIH4 1.75520, BK7 1.51680,
SIO2 1.45846.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -7.8434E-07 | 1.7523E-08 | -5.8084E-11 | 4.4903E-14 | 5.0784E-17 | -7.2011E-20 |
| 2 | -0.87623 | 3.1184E-05 | 8.6569E-09 | 1.7167E-09 | -7.3921E-12 | 5.7015E-15 | 2.6858E-17 |
| 12 | 0 | 2.3951E-06 | 1.1099E-08 | 1.6764E-10 | 1.2859E-13 | -1.5123E-15 | -1.8927E-18 |
| 13 | 0 | 2.0975E-05 | 4.4E-08 | -6.6749E-11 | 1.1233E-12 | 2.1064E-17 | -1.2502E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.4862 | mm | 0.0539 | printed | table |
| magnification | magnification |  | -0.0133 |  | 6e-05 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The paraxial focus is 0.05 mm behind it.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
