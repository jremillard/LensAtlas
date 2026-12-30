# Projection lens with small lateral color for a small panel, 12 mm, F/5, table 2B

- lens: US6195209B1/table-2b
- source: US6195209B1
- example: Table 2b, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 1
- object: finite
- focal_length_mm: 12.0137
- f_number: 5.0
- magnification: -0.0235
- object_field_mm: 762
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

- Object at a distance of 495.807 from surface 1.
- Stop: surface 6.
- Aperture: 4.962 mm diameter at the stop.
- Field: object heights up to 381.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -373.3806 | 3 | ACRYLIC | asphere |
| 2 | 13.4329 | 13.61509 | air | asphere |
| 3 | -197.8296 | 1.5 | LAC8 |  |
| 4 | 13.0362 | 4 | FD6 |  |
| 5 | 147.1213 | 10.49557 | air |  |
| 6 | infinity | 11.11013 | air | stop |
| 7 | 330.3008 | 9 | FCD1 |  |
| 8 | -9.6915 | 1.8 | NBFD15 |  |
| 9 | -24.8691 | 0.5 | air |  |
| 10 | 307.3694 | 8 | CF6 |  |
| 11 | -17.8236 | 0.5 | air |  |
| 12 | -91.4836 | 4 | ACRYLIC |  |
| 13 | -36.8932 | 2.52287 | air | asphere |
| 14 | infinity | 25.4 | SF1 |  |
| 15 | infinity | 25.4 | BK7 |  |
| 16 | infinity | 1.35 | BK7 |  |
| 17 | infinity | -0.00123 | air |  |

Index at 587.6 nm: ACRYLIC 1.49174, LAC8 1.71300, FD6 1.80518, FCD1 1.49700, NBFD15 1.80610, CF6
1.51742, SF1 1.71736, BK7 1.51680.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.7194E-04 | -7.5475E-07 | 2.1301E-10 | 1.0133E-11 | -2.75E-14 | 2.1094E-17 |
| 2 | -0.1644 | 1.6679E-04 | 1.6614E-06 | -1.7644E-08 | -6.5292E-11 | 4.4482E-13 | 7.6509E-15 |
| 13 | 0 | 2.0353E-05 | -6.342E-09 | 4.002E-10 | -1.3029E-12 | -4.9655E-15 | 5.6123E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.0137 | mm | 0.0481 | printed | table |
| magnification | magnification |  | -0.0235 |  | 9.4e-05 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The paraxial focus is 0.03 mm behind it.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
