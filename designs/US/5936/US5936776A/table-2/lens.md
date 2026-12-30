# Focusable projection lens for large screens, cathode ray tube, 133-136 mm, F/1.14-1.21, table 2

- lens: US5936776A/table-2
- source: US5936776A
- example: Table 2, in text.md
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
| 1 | 133.376 | 1.21 | -0.073 | 2011.04 | 920 | 121.07 | 8.666 | 15.152 | 0.007 |
| 2 | 134.896 | 1.17 | -0.0445 | 3216.36 | 1500 | 121.42 | 7.538 | 12.082 | 0.007 |
| 3 | 136.358 | 1.14 | -0.0175 | 7977.86 | 3700 | 120.66 | 6.295 | 9.157 | 0.006 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.2999 | 20 | ACRYLIC | asphere |
| 2 | -1470.8759 | d2 | air | asphere |
| 3 | 176.0888 | 16 | ACRYLIC | asphere |
| 4 | 88.204 | 8 | air | asphere |
| 5 | 1513.0971 | 5.89 | FD14 |  |
| 6 | 124.2907 | 0.055 | air |  |
| 7 | 124.61 | 31.1 | BACD5 |  |
| 8 | -251.5435 | 0.2 | air |  |
| 9 | 91.3454 | 33.37 | BACD5 |  |
| 10 | -434.5025 | 8.79 | air |  |
| 11 | 1284.702 | 8.8 | ACRYLIC | asphere |
| 12 | 387.3041 | 38.72 | air | asphere |
| 13 | -144.7297 | 10.1 | ACRYLIC | asphere |
| 14 | -3604.0411 | d14 | air | asphere |
| 15 | -104.6496 | 4 | ACRYLIC | asphere |
| 16 | -88 | 7.48 | 1.432/55 |  |
| 17 | infinity | 10.3 | 1.539/59 |  |
| 18 | infinity | d18 | air |  |

Index at 546.1 nm: ACRYLIC 1.49354, FD14 1.76866, BACD5 1.59142.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.2383E-07 | -7.3566E-11 | -1.1297E-15 | -1.2815E-18 | -6.0722E-23 | 6.8198E-26 |
| 2 | 0 | -4.34E-09 | -9.1021E-11 | 1.4173E-15 | 1.1015E-18 | -1.8614E-22 | 3.1598E-26 |
| 3 | 0 | -1.2598E-06 | 1.1729E-10 | -8.9211E-15 | 8.1323E-19 | 8.7118E-23 | -6.6213E-26 |
| 4 | 0 | -1.7888E-06 | 1.6828E-10 | -2.4113E-15 | -6.7715E-18 | 1.2061E-21 | -8.2044E-26 |
| 11 | 0 | 4.3378E-07 | -2.2939E-10 | 2.5757E-14 | -2.6463E-17 | 1.4467E-20 | -3.3247E-24 |
| 12 | 0 | 7.1797E-07 | -1.4005E-10 | -1.7508E-13 | 1.3575E-16 | -6.5255E-20 | 9.3449E-24 |
| 13 | 0 | -2.764E-06 | -6.0873E-10 | 4.902E-13 | -1.8613E-16 | -1.4151E-19 | 7.1512E-23 |
| 14 | 0 | -2.488E-06 | -1.3751E-10 | 4.4652E-13 | -3.7105E-16 | 1.2365E-19 | -1.0036E-23 |
| 15 | 0 | -1.7708E-06 | 1.5462E-09 | -1.1338E-12 | 4.6664E-16 | -9.7894E-20 | 9.2391E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 133.376 | mm | 0.534 | printed | table |
| magnification_1 | magnification | position 1 | -0.073 |  | 0.000292 | printed | table |
| f_2 | focal length | position 2 | 134.896 | mm | 0.54 | printed | table |
| magnification_2 | magnification | position 2 | -0.0445 |  | 0.000178 | printed | table |
| f_3 | focal length | position 3 | 136.358 | mm | 0.545 | printed | table |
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
