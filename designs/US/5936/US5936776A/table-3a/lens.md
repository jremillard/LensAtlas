# Focusable projection lens for large screens, cathode ray tube, 133-135 mm, F/1.12-1.16, table 3A

- lens: US5936776A/table-3a
- source: US5936776A
- example: Table 3a, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 3
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- object_field_mm: 5760
- wavelength_um: 0.5461
- reading: AI

## Description

A lens that throws the picture of a cathode ray tube from the front on a large screen of 1.5 m and
more. It is coupled to the tube by a liquid and can be focused for screens of different size. By
U.S. Precision Lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name, or as index / Abbe number. The index is that at the e line (546.1
  nm), see below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Aperture: see the table.
- Field: object heights up to 2880. The largest one of each position is in the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d2 | d15 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 132.571 | 1.16 | -0.0593 | 2423.05 | 1120 | 115.61 | 1.926 | 18.305 | 0.002 |
| 2 | 133.736 | 1.14 | -0.0442 | 3214.06 | 1500 | 116.01 | 1.582 | 16.812 | 0 |
| 3 | 135.439 | 1.12 | -0.0229 | 6104.03 | 2880 | 116.2 | 1.093 | 14.682 | -0.003 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.7164 | 20.37 | ACRYLIC | asphere |
| 2 | -2252.9261 | d2 | air | asphere |
| 3 | 136.1761 | 14.06 | ACRYLIC | asphere |
| 4 | 95.4612 | 17.5524 | air | asphere |
| 5 | -570.5465 | 5.89 | FD1 | stop |
| 6 | 107.3514 | 0.84986 | air |  |
| 7 | 112.0741 | 28 | BACD5 |  |
| 8 | -247.8398 | 0.2 | air |  |
| 9 | 112.0741 | 28 | BACD5 |  |
| 10 | -247.8398 | 0.82 | air |  |
| 11 | 4394.541 | 9 | ACRYLIC | asphere |
| 12 | 1589.99 | 7.34591 | air | asphere |
| 13 | infinity | 37.5 | air |  |
| 14 | -217.0705 | 7.5 | ACRYLIC | asphere |
| 15 | -9341.5518 | d15 | air | asphere |
| 16 | -73.8501 | 4 | ACRYLIC | asphere |
| 17 | -70 | 7.48 | 1.432/55 |  |
| 18 | infinity | 10.3 | 1.539/59 |  |
| 19 | infinity | d19 | air |  |

Index at 546.1 nm: ACRYLIC 1.49201, FD1 1.72315, BACD5 1.59142.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | 1.046E-07 | -3.507E-11 | -2.9197E-15 | 1.325E-18 | -1.1776E-21 | 8.5692E-26 |
| 2 | 0 | 2.1519E-07 | -8.0922E-11 | 2.3426E-15 | -9.4497E-19 | 1.9366E-22 | -5.3061E-26 |
| 3 | 1.4 | -8.2429E-07 | 1.8867E-11 | -1.7902E-14 | 1.0207E-17 | -1.3591E-21 | 2.6542E-26 |
| 4 | 0 | -9.6081E-07 | 4.9746E-11 | 3.0592E-14 | -9.477E-18 | 1.1908E-21 | -1.1959E-25 |
| 11 | 90 | 5.6055E-07 | -1.7961E-11 | 1.6771E-14 | -1.5644E-17 | 5.7995E-21 | -1.5444E-24 |
| 12 | 0 | 4.4506E-07 | 1.5044E-11 | -5.5971E-14 | 2.7733E-17 | -1.1835E-20 | 8.0704E-25 |
| 14 | 0 | -3.4545E-06 | -5.956E-10 | 8.5736E-13 | -4.2268E-16 | 5.4986E-20 | 1.1607E-23 |
| 15 | -12 | -2.9763E-06 | -1.1018E-10 | 2.5077E-13 | -9.0641E-18 | -3.5909E-20 | 1.0994E-23 |
| 16 | 0 | -1.0775E-06 | 9.4275E-10 | -1.167E-12 | 7.5071E-16 | -2.3206E-19 | 2.8308E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 132.571 | mm | 0.53 | printed | table |
| magnification_1 | magnification | position 1 | -0.0593 |  | 0.0002372 | printed | table |
| f_2 | focal length | position 2 | 133.736 | mm | 0.535 | printed | table |
| magnification_2 | magnification | position 2 | -0.0442 |  | 0.0001768 | printed | table |
| f_3 | focal length | position 3 | 135.439 | mm | 0.542 | printed | table |
| magnification_3 | magnification | position 3 | -0.0229 |  | 9.16e-05 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.00 mm.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The patent does not print the index of the plastics and of most glasses. That of ACRYLIC (1.49201)
  follows from the printed powers of the single lenses.
- Surface 13: the text has the number 28 for the radius. It is the misread sign for infinity, as in
  the other tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
