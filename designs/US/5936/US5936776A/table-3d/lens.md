# Focusable projection lens for large screens, cathode ray tube, 131-135 mm, F/1.17-1.22, table 3D

- lens: US5936776A/table-3d
- source: US5936776A
- example: Table 3d, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 4
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- object_field_mm: 7400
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
- Field: object heights up to 3700. The largest one of each position is in the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d2 | d15 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 130.62 | 1.22 | -0.073 | 1975.52 | 889 | 110.05 | 1.7 | 18.44 | -0.008 |
| 2 | 132.603 | 1.19 | -0.047 | 3009.08 | 1400 | 109.56 | 1.2 | 15.87 | 0 |
| 3 | 134.234 | 1.17 | -0.026 | 5351.86 | 2540 | 109.09 | 0.6 | 13.79 | -0.001 |
| 4 | 134.869 | 1.17 | -0.018 | 7682.22 | 3700 | 108.48 | 0.4 | 13 | -0.007 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.3954 | 20.97 | ACRYLIC | asphere |
| 2 | -2305.1919 | d2 | air | asphere |
| 3 | 136.1761 | 14.06 | ACRYLIC | asphere |
| 4 | 95.4612 | 16.59 | air | asphere |
| 5 | -570.5465 | 5.89 | FD1 | stop |
| 6 | 107.3514 | 0.84986 | air |  |
| 7 | 112.0741 | 28 | BACD5 |  |
| 8 | -247.8398 | 0.2 | air |  |
| 9 | 112.0741 | 28 | BACD5 |  |
| 10 | -247.8398 | 0.82 | air |  |
| 11 | 4394.541 | 9 | ACRYLIC | asphere |
| 12 | 1589.99 | 7.34591 | air | asphere |
| 13 | infinity | 37.5 | air |  |
| 14 | -199.2794 | 8.23 | ACRYLIC | asphere |
| 15 | -2366.7481 | d15 | air | asphere |
| 16 | -73.8501 | 4 | ACRYLIC | asphere |
| 17 | -70 | 7.48 | 1.432/55 |  |
| 18 | infinity | 10.3 | 1.539/59 |  |
| 19 | infinity | d19 | air |  |

Index at 546.1 nm: ACRYLIC 1.49200, FD1 1.72315, BACD5 1.59142.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | 1.0119E-07 | -3.5184E-11 | -1.2054E-15 | 1.8548E-19 | -9.1683E-22 | 6.1595E-26 |
| 2 | 0 | 2.1258E-07 | -7.1908E-11 | -6.7969E-15 | 2.6263E-18 | -4.8371E-22 | -2.4715E-27 |
| 3 | 1.4 | -8.2429E-07 | 1.8867E-11 | -1.7902E-14 | 1.0207E-17 | -1.3591E-21 | 2.6542E-26 |
| 4 | 0 | -9.6081E-07 | 4.9746E-11 | 3.0592E-14 | -9.477E-18 | 1.1908E-21 | -1.1959E-25 |
| 11 | 90 | 5.6055E-07 | -1.7961E-11 | 1.6771E-14 | -1.5644E-17 | 5.7995E-21 | -1.5444E-24 |
| 12 | 0 | 4.4506E-07 | 1.5044E-11 | -5.5971E-14 | 2.7733E-17 | -1.1835E-20 | 8.0704E-25 |
| 14 | 0 | -3.2974E-06 | -3.6947E-10 | 6.3662E-13 | -4.1618E-16 | 1.0864E-19 | -3.991E-24 |
| 15 | -12 | -2.7996E-06 | 6.766E-11 | 9.4756E-14 | 1.9549E-17 | -2.6809E-20 | 7.8795E-24 |
| 16 | 0 | -1.0775E-06 | 9.4275E-10 | -1.167E-12 | 7.5071E-16 | -2.3206E-19 | 2.8308E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 130.62 | mm | 0.522 | printed | table |
| magnification_1 | magnification | position 1 | -0.073 |  | 0.000292 | printed | table |
| f_2 | focal length | position 2 | 132.603 | mm | 0.53 | printed | table |
| magnification_2 | magnification | position 2 | -0.047 |  | 0.000188 | printed | table |
| f_3 | focal length | position 3 | 134.234 | mm | 0.537 | printed | table |
| magnification_3 | magnification | position 3 | -0.026 |  | 0.000104 | printed | table |
| f_4 | focal length | position 4 | 134.869 | mm | 0.539 | printed | table |
| magnification_4 | magnification | position 4 | -0.018 |  | 7.2e-05 | printed | table |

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
- The patent does not print the index of the plastics and of most glasses. That of ACRYLIC (1.49200)
  follows from the printed powers of the single lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
