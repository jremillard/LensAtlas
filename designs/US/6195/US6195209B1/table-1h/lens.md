# Projection lens with small lateral color for a small panel, 13.4 mm, F/3, table 1H

- lens: US6195209B1/table-1h
- source: US6195209B1
- example: Table 1h, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 1
- object: finite
- focal_length_mm: 13.4075
- f_number: 3.0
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

- Object at a distance of 989.871 from surface 1.
- Stop: surface 6.
- Aperture: 9.726 mm diameter at the stop.
- Field: object heights up to 762.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.3121 | 3.32 | ACRYLIC | asphere |
| 2 | 10.934 | 17.7133 | air | asphere |
| 3 | -90.1977 | 1.66 | LAC8 |  |
| 4 | 55.5315 | 5.395 | FD15 |  |
| 5 | -36.9749 | 16.0215 | air |  |
| 6 | infinity | 16.75151 | air | stop |
| 7 | infinity | 7.885 | FC5 |  |
| 8 | -17.4485 | 1.66 | FD6 |  |
| 9 | -45.6537 | 0.415 | air |  |
| 10 | 73.8137 | 8.3 | BACD5 |  |
| 11 | -31.7233 | 0.415 | air |  |
| 12 | -332 | 4.98 | ACRYLIC |  |
| 13 | -43.6995 | 5.554 | air | asphere |
| 14 | infinity | 30 | BSC7 |  |
| 15 | infinity | 2.75 | SIO2 |  |
| 16 | infinity | 5.01303 | air |  |

Index at 587.6 nm: ACRYLIC 1.49174, LAC8 1.71300, FD15 1.69894, FC5 1.48749, FD6 1.80518, BACD5
1.58913, BSC7 1.51680, SIO2 1.45846.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.593E-07 | 8.2239E-09 | -7.0588E-11 | 7.1058E-14 | 1.3597E-16 | -1.5686E-19 |
| 2 | -0.87623 | 2.4857E-05 | -4.0707E-08 | 1.484E-09 | -7.8653E-12 | -1.4656E-14 | 1.2211E-16 |
| 13 | 0 | 1.4517E-05 | 2.2248E-08 | -1.3968E-10 | 6.5242E-13 | -1.6562E-15 | 2.2768E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.4075 | mm | 0.0536 | printed | table |
| magnification | magnification |  | -0.0133 |  | 6e-05 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The paraxial focus is 0.08 mm behind it.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
