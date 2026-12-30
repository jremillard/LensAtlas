# Focusable projection lens for large screens, cathode ray tube, 133-136 mm, F/1.07-1.14, table 1

- lens: US5936776A/table-1
- source: US5936776A
- example: Table 1, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 3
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
- Stop: 21.77 behind surface 7, as printed in the patent.
- Aperture: see the table.
- Field: object heights up to 3700. The largest one of each position is in the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d2 | d14 | d18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 133.446 | 1.14 | -0.073 | 2008.86 | 920 | 128.95 | 9.598 | 15.483 | -0.005 |
| 2 | 134.93 | 1.1 | -0.0445 | 3214 | 1500 | 129.69 | 8.373 | 12.437 | 0.006 |
| 3 | 136.32 | 1.07 | -0.0175 | 7972.56 | 3700 | 129.11 | 7.047 | 9.599 | 0.002 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.4728 | 20 | ACRYLIC | asphere |
| 2 | -1697.8961 | d2 | air | asphere |
| 3 | 169.4013 | 16 | ACRYLIC | asphere |
| 4 | 87.2097 | 9.22 | air | asphere |
| 5 | 1513.0971 | 5.89 | FD14 |  |
| 6 | 124.2907 | 0.055 | air |  |
| 7 | 124.593 | 31.1 | BACD5 |  |
| 8 | -251.5435 | 0.2 | air |  |
| 9 | 91.3454 | 33.37 | BACD5 |  |
| 10 | -434.5025 | 5.3 | air |  |
| 11 | -6175.938 | 13.43 | ACRYLIC | asphere |
| 12 | 655.8596 | 39.76 | air | asphere |
| 13 | -152.2659 | 8 | ACRYLIC | asphere |
| 14 | -25432.3389 | d14 | air | asphere |
| 15 | -104.6496 | 4 | ACRYLIC | asphere |
| 16 | -88 | 7.48 | 1.432/55 |  |
| 17 | infinity | 10.3 | 1.539/59 |  |
| 18 | infinity | d18 | air |  |

Index at 546.1 nm: ACRYLIC 1.49354, FD14 1.76866, BACD5 1.59142.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.9873E-08 | -5.5387E-11 | 1.0693E-15 | -8.7256E-19 | -2.5226E-22 | 7.1829E-26 |
| 2 | 0 | 1.0781E-07 | -7.255E-11 | 1.9791E-16 | 6.1396E-19 | -1.264E-22 | 3.2361E-26 |
| 3 | 0 | -1.1549E-06 | 1.0513E-10 | -1.0901E-14 | 1.0975E-18 | 3.0961E-22 | -7.7844E-26 |
| 4 | 0 | -1.6679E-06 | 1.4557E-10 | 2.2439E-15 | -5.5246E-18 | 8.562E-22 | -6.1465E-26 |
| 11 | 0 | 5.9606E-07 | -1.4945E-10 | 5.4336E-14 | -2.5931E-17 | 6.0005E-21 | -9.4892E-25 |
| 12 | 0 | 8.4395E-07 | -1.0253E-11 | -9.974E-14 | 6.5104E-17 | -2.648E-20 | 7.5907E-25 |
| 13 | 0 | -3.6755E-06 | 1.1736E-11 | 2.2425E-13 | -2.6703E-16 | -4.1654E-21 | 3.2881E-23 |
| 14 | 0 | -3.3981E-06 | 5.0606E-10 | 4.2038E-15 | -2.029E-16 | 9.2628E-20 | -7.5753E-24 |
| 15 | 0 | -1.7708E-06 | 1.5462E-09 | -1.1338E-12 | 4.6664E-16 | -9.7894E-20 | 9.2391E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 133.446 | mm | 0.534 | printed | table |
| magnification_1 | magnification | position 1 | -0.073 |  | 0.000292 | printed | table |
| f_2 | focal length | position 2 | 134.93 | mm | 0.54 | printed | table |
| magnification_2 | magnification | position 2 | -0.0445 |  | 0.000178 | printed | table |
| f_3 | focal length | position 3 | 136.32 | mm | 0.545 | printed | table |
| magnification_3 | magnification | position 3 | -0.0175 |  | 7e-05 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.02 mm.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The patent does not print the index of the plastics and of most glasses. That of ACRYLIC (1.49354)
  follows from the printed powers of the single lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
