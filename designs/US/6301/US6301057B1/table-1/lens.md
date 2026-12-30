# Long projection lens for a liquid crystal or mirror panel, 555-619 mm, F/4.5-5, table 1

- lens: US6301057B1/table-1
- source: US6301057B1
- example: Table 1, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 5
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- object_field_mm: 10200
- wavelength_um: 0.5461
- reading: AI

## Description

A long lens for projecting the picture of a liquid crystal or micromirror panel from far away. It
has three groups. The enlargement and the focal length are changed by moving them. By Corning
Precision Lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name, or as index / Abbe number. The index is that at the e line (546.1
  nm), see below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Aperture: see the table.
- Field: object heights up to 5100. The largest one of each position is in the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d2 | d6 | d10 | d11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 582.058 | 4.5 | -0.02 | 29718.4 | 5100 | 112.54 | 93.6 | 90.628 | -160 | 503.973 |
| 2 | 581.922 | 4.66 | -0.11 | 5903.86 | 940 | 108.77 | 95.1 | 90.628 | -108.143 | 503.989 |
| 3 | 581.974 | 4.5 | -0.07 | 8928.25 | 1456 | 112.64 | 94.53 | 90.628 | -131.193 | 503.986 |
| 4 | 618.995 | 5 | -0.0745 | 8950.51 | 1366 | 100.94 | 94.53 | 74.5 | -74.62 | 504.004 |
| 5 | 554.69 | 4.5 | -0.0663 | 8960.51 | 1540 | 112.86 | 94.53 | 103.89 | -172.691 | 503.963 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1634.374 | 20 | ACRYLIC |  |
| 2 | 1106.59 | d2 | air | asphere |
| 3 | 6000.0001 | 12 | FD14 |  |
| 4 | 301.7851 | 11.37822 | air |  |
| 5 | 322.8628 | 33.6 | BACD18 |  |
| 6 | -195.198 | d6 | air |  |
| 7 | -263.7858 | 13 | BACD18 |  |
| 8 | -194.8775 | 54.52309 | air |  |
| 9 | -159.2364 | 9 | FC5 |  |
| 10 | 3900.0001 | d10 | air |  |
| 11 | infinity | d11 | air | stop |

Index at 546.1 nm: ACRYLIC 1.49354, FD14 1.76866, BACD18 1.64129, FC5 1.48914.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.5 | 5.4286E-08 | 2.0878E-12 | -6.0772E-16 | 2.857E-19 | -4.794E-23 | 2.9585E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 582.058 | mm | 2.33 | printed | table |
| magnification_1 | magnification | position 1 | -0.02 |  | 8e-05 | printed | table |
| f_2 | focal length | position 2 | 581.922 | mm | 2.33 | printed | table |
| magnification_2 | magnification | position 2 | -0.11 |  | 0.00044 | printed | table |
| f_3 | focal length | position 3 | 581.974 | mm | 2.33 | printed | table |
| magnification_3 | magnification | position 3 | -0.07 |  | 0.00028 | printed | table |
| f_4 | focal length | position 4 | 618.995 | mm | 2.48 | printed | table |
| magnification_4 | magnification | position 4 | -0.0745 |  | 0.000298 | printed | table |
| f_5 | focal length | position 5 | 554.69 | mm | 2.22 | printed | table |
| magnification_5 | magnification | position 5 | -0.0663 |  | 0.0002652 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.06 mm.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The patent does not print the index of the plastics and of most glasses. That of ACRYLIC (1.49354)
  follows from the printed powers of the single lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
