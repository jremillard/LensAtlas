# Zooming projection lens for a large liquid crystal panel, 321-388 mm, F/3.93-4.15, table 3

- lens: US6023375A/table-3
- source: US6023375A
- example: Table 3, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere, ideal lens
- materials: glass names
- configurations: 5
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- object_field_mm: 7802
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
- Stop: surface 14.
- Aperture: see the table.
- Field: object heights up to 3901. The largest one of each position is in the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d9 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 363.715 | 3.93 | -0.11 | 3229.58 | 1360 | 82.432 | 5.227 | -69.256 | 9.957 |
| 2 | 334.551 | 3.93 | -0.04 | 8319.72 | 3750 | 82.572 | 5.227 | -92.613 | 9.99 |
| 3 | 388.269 | 4.15 | -0.16 | 2322.07 | 935 | 77.947 | 5.227 | -52.312 | 9.935 |
| 4 | 320.597 | 3.93 | -0.0384 | 8331.49 | 3901 | 82.662 | 14.7 | -116.47 | 9.997 |
| 5 | 342.287 | 3.93 | -0.0409 | 8312.39 | 3672 | 82.524 | 0.777 | -80.14 | 9.993 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5 | air |  |
| 2 | sphere | 83.1719 | 13 | BACED5 |  |
| 3 | sphere | 233.9264 | 13.33 | air |  |
| 4 | sphere | -485.5457 | 6.47 | FD2 |  |
| 5 | sphere | 105.3363 | 25.75 | air |  |
| 6 | even asphere | 154.1888 | 10 | ACRYLIC |  |
| 7 | even asphere | 174.3731 | 2 | air |  |
| 8 | sphere | 284.2298 | 14.7 | BACD5 |  |
| 9 | sphere | -139.0179 | d9 | air |  |
| 10 | even asphere | -585.4332 | 11.69 | ACRYLIC |  |
| 11 | sphere | -164.0203 | 15.47 | air |  |
| 12 | even asphere | -131.3993 | 7.79 | ACRYLIC |  |
| 13 | even asphere | 452.6431 | d13 | air |  |
| 14 | sphere | infinity | 321.37 | air | stop |
| 15 | sphere | infinity | 2 | ACRYLIC |  |
| 16 | sphere | infinity | 0 | air | flat back of the Fresnel lens |
| 17 | ideal lens | infinity | d17 | air | focal length 294.01 |

Index at 546.1 nm: BACED5 1.66152, FD2 1.65225, ACRYLIC 1.49354, BACD5 1.59142.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | -7.045E-07 | -1.4118E-11 | -4.6437E-14 | 2.0991E-17 | -8.3654E-21 | 1.8668E-24 |
| 7 | 0 | -5.8899E-07 | 1.3633E-12 | 5.5836E-14 | -8.2367E-17 | 3.4781E-20 | -4.8293E-24 |
| 10 | 0 | -4.2671E-08 | 2.3388E-10 | -1.2627E-13 | 6.6272E-17 | -2.364E-20 | 3.6813E-24 |
| 12 | 0 | -5.3253E-07 | -1.0642E-10 | 3.9159E-14 | -9.0601E-18 | 6.1443E-21 | -1.7273E-24 |
| 13 | 0 | -4.8337E-07 | 1.0322E-10 | -3.0287E-14 | 1.756E-17 | -4.5633E-21 | 3.8509E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 363.715 | mm | 1.45 | printed | table |
| magnification_1 | magnification | position 1 | -0.11 |  | 0.00044 | printed | table |
| f_2 | focal length | position 2 | 334.551 | mm | 1.34 | printed | table |
| magnification_2 | magnification | position 2 | -0.04 |  | 0.00016 | printed | table |
| f_3 | focal length | position 3 | 388.269 | mm | 1.55 | printed | table |
| magnification_3 | magnification | position 3 | -0.16 |  | 0.00064 | printed | table |
| f_4 | focal length | position 4 | 320.597 | mm | 1.28 | printed | table |
| magnification_4 | magnification | position 4 | -0.0384 |  | 0.0001536 | printed | table |
| f_5 | focal length | position 5 | 342.287 | mm | 1.37 | printed | table |
| magnification_5 | magnification | position 5 | -0.0409 |  | 0.0001636 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.03 mm.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The patent does not print the index of the plastics and of most glasses. That of ACRYLIC (1.49354)
  follows from the printed powers of the single lenses.
- The last lens is a Fresnel lens in front of the panel, 2 mm thick. The patent prints it as if it
  were a smooth lens (radius -145.176, conic constant -1). A Fresnel lens has the power of such a
  lens but is flat, so here a flat plate and an ideal lens with its printed focal length stand for
  it.
- The table was read by an AI from the text of the patent and traced before it was taken.
