# Projection lens with small lateral color for a small panel, 13 mm, F/5, table 8

- lens: US6195209B1/table-8
- source: US6195209B1
- example: Table 8, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere, conic
- materials: glass names
- configurations: 1
- object: finite
- focal_length_mm: 13.0189
- f_number: 5.0
- magnification: -0.0129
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

- Object at a distance of 997.65 from surface 1.
- Stop: surface 6.
- Aperture: 5.159 mm diameter at the stop.
- Field: object heights up to 762.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -69.1029 | 3 | ACRYLIC | asphere |
| 2 | 12.0133 | 14.95814 | air | asphere |
| 3 | 52.8059 | 1.5 | LAC8 |  |
| 4 | 20.8924 | 4 | FD6 |  |
| 5 | 6822.6337 | 10.10479 | air |  |
| 6 | infinity | 11.17415 | air | stop |
| 7 | -21.0369 | 2 | LAC8 |  |
| 8 | -48.5214 | 0 | air |  |
| 9 | 69.3003 | 9 | FCD1 |  |
| 10 | -11.6491 | 1.8 | NBFD10 |  |
| 11 | -24.2392 | 0.5 | air |  |
| 12 | 81.0635 | 7 | FCD1 |  |
| 13 | -22.5172 | 0.02752 | air |  |
| 14 | -161.0142 | 4 | ACRYLIC |  |
| 15 | -38.318 | 1.19361 | air | asphere |
| 16 | infinity | 25.4 | SF1 |  |
| 17 | infinity | 25.4 | BK7 |  |
| 18 | infinity | 1.35 | BK7 |  |
| 19 | infinity | 0.00022 | air |  |

Index at 587.6 nm: ACRYLIC 1.49174, LAC8 1.71300, FD6 1.80518, FCD1 1.49700, NBFD10 1.83400, SF1
1.71736, BK7 1.51680.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 9.224E-05 | -4.1721E-07 | 2.5954E-10 | 6.5126E-12 | -2.9931E-14 | 4.4923E-17 |
| 2 | -0.1644 | 3.0646E-05 | 4.8714E-07 | -8.0516E-09 | -3.5004E-11 | 5.8691E-13 | -1.8014E-15 |
| 15 | 0 | 2.3562E-05 | 7.3015E-09 | 1.0779E-10 | -5.4851E-14 | -4.0961E-15 | 1.9036E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.0189 | mm | 0.0521 | printed | table |
| magnification | magnification |  | -0.0129 |  | 6e-05 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place
  for the whole picture. The paraxial focus is 0.03 mm behind it.
- Misprint: the term A8 of surface 2 is printed as "-8.0S16E-09". It is read as -8.0516E-09; with
  it the picture is sharp up to the edge.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at
  the edge of the picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
