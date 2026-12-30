# Zooming projection lens for a large liquid crystal panel, 319-366 mm, F/3.93-4.02, table 2

- lens: US6023375A/table-2
- source: US6023375A
- example: Table 2, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere, ideal lens
- materials: glass names
- configurations: 3
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- object_field_mm: 7500
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a large liquid crystal panel whose dots are about 0.2 mm wide. The colors meet within a
quarter of a dot. The enlargement is changed by moving the two groups. By U.S. Precision Lens.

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
- Field: object heights up to 3750. The largest one of each position is in the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d2 | d10 | d14 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 344.98 | 3.93 | -0.11 | 3122.63 | 1370 | 71.697 | 10.566 | -70.095 | 9.995 |
| 2 | 319.279 | 3.93 | -0.04 | 7995.69 | 3750 | 71.735 | 10.007 | -91.034 | 10.009 |
| 3 | 365.941 | 4.02 | -0.16 | 2251.24 | 935 | 70.028 | 10.817 | -55.028 | 9.997 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 80.2345 | 13.6 | BACD18 |  |
| 2 | sphere | 189.5129 | d2 | air |  |
| 3 | even asphere | -350.9185 | 8.71 | STYRENE |  |
| 4 | even asphere | 128.9831 | 20.5023 | air |  |
| 5 | even asphere | 335.8461 | 12.44 | ACRYLIC |  |
| 6 | even asphere | 1374.9859 | 1.46824 | air |  |
| 7 | even asphere | 121.377 | 24.04 | ACRYLIC |  |
| 8 | even asphere | -180.9905 | 36.06 | air |  |
| 9 | even asphere | -57.9805 | 8.71 | ACRYLIC |  |
| 10 | even asphere | -136.897 | d10 | air |  |
| 11 | sphere | infinity | 278 | air | stop |
| 12 | sphere | infinity | 2 | ACRYLIC |  |
| 13 | sphere | infinity | 0 | air | flat back of the Fresnel lens |
| 14 | ideal lens | infinity | d14 | air | focal length 294.01 |

Index at 546.1 nm: BACD18 1.64129, STYRENE 1.59495, ACRYLIC 1.49354.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.759E-08 | 5.0387E-11 | -3.3204E-14 | 7.6014E-18 | 2.2646E-21 | -1.2446E-24 |
| 4 | 0.5 | 1.6747E-07 | 8.4654E-11 | 1.7954E-14 | -1.0849E-17 | 1.2013E-20 | -2.5146E-24 |
| 5 | 20 | 2.5567E-08 | -5.6794E-11 | -1.0633E-14 | 1.2259E-18 | -1.8325E-22 | -9.9762E-25 |
| 6 | 0 | -5.003E-07 | -1.5892E-10 | 4.7261E-15 | -3.4141E-18 | -1.1894E-21 | -2.7529E-26 |
| 7 | -1.8 | -2.4788E-07 | -3.3215E-11 | -1.5518E-14 | 1.6811E-18 | -5.1058E-22 | -1.1613E-24 |
| 8 | 0 | -1.48E-07 | -5.802E-11 | -6.5836E-15 | -8.4681E-18 | -1.9423E-21 | 1.6749E-26 |
| 9 | 0 | -7.1616E-07 | 5.7268E-11 | 5.076E-14 | 1.3376E-17 | -1.6262E-20 | 4.2647E-24 |
| 10 | 0 | -3.637E-07 | 1.983E-10 | -1.0978E-14 | -1.4929E-18 | -2.8229E-22 | 7.7082E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 344.98 | mm | 1.38 | printed | table |
| magnification_1 | magnification | position 1 | -0.11 |  | 0.00044 | printed | table |
| f_2 | focal length | position 2 | 319.279 | mm | 1.28 | printed | table |
| magnification_2 | magnification | position 2 | -0.04 |  | 0.00016 | printed | table |
| f_3 | focal length | position 3 | 365.941 | mm | 1.46 | printed | table |
| magnification_3 | magnification | position 3 | -0.16 |  | 0.00064 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.25 mm.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The patent does not print the index of the plastics and of most glasses. That of ACRYLIC (1.49354)
  follows from the printed powers of the single lenses.
- The last lens is a Fresnel lens in front of the panel, 2 mm thick. The patent prints it as if it
  were a smooth lens (radius -145.176, conic constant -1). A Fresnel lens has the power of such a
  lens but is flat, so here a flat plate and an ideal lens with its printed focal length stand for
  it.
- Asphere of surface 8: the power of ten of A8 is damaged in the text and was read as -15.
- The table was read by an AI from the text of the patent and traced before it was taken.
