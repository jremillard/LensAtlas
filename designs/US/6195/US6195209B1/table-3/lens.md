# Projection lens with small lateral color for a small panel, 18.3 mm, F/2.4, table 3

- lens: US6195209B1/table-3
- source: US6195209B1
- example: Table 3, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere, conic
- materials: glass names
- configurations: 1
- object: finite
- focal_length_mm: 18.3066
- f_number: 2.4
- magnification: -0.0202
- object_field_mm: 1625.6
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

- Object at a distance of 875.778 from surface 1.
- Stop: surface 10.
- Aperture: 15.99 mm diameter at the stop.
- Field: object heights up to 812.8.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55 | 6 | ACRYLIC | asphere |
| 2 | 17.7228 | 16.70218 | air | asphere |
| 3 | 80.5325 | 5 | ACRYLIC | asphere |
| 4 | 19.6134 | 10.74501 | air | asphere |
| 5 | -59.7073 | 2 | S-FPL53 |  |
| 6 | 40.1547 | 8.5 | S-LAH66 |  |
| 7 | -92.7858 | 0.5 | air |  |
| 8 | 36.552 | 4.5 | NBFD10 |  |
| 9 | 58.4439 | 17.93803 | air |  |
| 10 | infinity | 16.16397 | air | stop |
| 11 | -244.0248 | 10 | S-FPL51 |  |
| 12 | -18.4972 | 2 | NBFD15 |  |
| 13 | -69.9376 | 0.5 | air |  |
| 14 | 73.9485 | 12 | S-FPL51 |  |
| 15 | -44.0735 | 0.5 | air |  |
| 16 | 1435.0179 | 6 | FC5 |  |
| 17 | -111.9515 | 0.5 | air |  |
| 18 | 128.8048 | 8 | ACRYLIC | asphere |
| 19 | -66.7794 | 5.55641 | air | asphere |
| 20 | infinity | 40 | 1.604/63.8 |  |
| 21 | infinity | 2 | BK7 |  |
| 22 | infinity | 5.01034 | air |  |

Index at 587.6 nm: ACRYLIC 1.49174, S-FPL53 1.43875, S-LAH66 1.77250, NBFD10 1.83400, S-FPL51
1.49700, NBFD15 1.80610, FC5 1.48749, BK7 1.51680.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.372E-06 | -4.1636E-09 | -3.3306E-12 | 1.6221E-14 | -1.6955E-17 | 5.7242E-21 |
| 2 | -0.71726 | 1.1106E-05 | 1.7218E-08 | -1.4102E-11 | -1.4782E-13 | 1.0253E-15 | -9.916E-19 |
| 3 | 0 | 4.5674E-06 | 1.5449E-10 | -3.527E-13 | -1.5663E-14 | 4.6591E-18 | 4.283E-20 |
| 4 | 0 | -8.5546E-06 | -1.5848E-08 | -1.321E-10 | -4.2174E-14 | 5.4509E-16 | -2.042E-18 |
| 18 | -64.6 | 0 | 0 | 0 | 0 | 0 | 0 |
| 19 | 0 | 1.2888E-06 | 1.3113E-08 | -3.9578E-11 | 9.0021E-14 | -1.056E-16 | 5.2799E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.3066 | mm | 0.0732 | printed | table |
| magnification | magnification |  | -0.0202 |  | 8.08e-05 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The paraxial focus is 0.07 mm behind it.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- Material 604638: the six digits are index and Abbe number of the glass, 1.604 and 63.8.
- The table was read by an AI from the text of the patent and traced before it was taken.
