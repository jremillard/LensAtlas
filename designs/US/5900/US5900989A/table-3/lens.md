# Zoom projection lens for a pixel panel, 554.718 to 612.01 mm

- lens: US5900989A/table-3
- source: US5900989A
- example: Table 3
- type: zoom projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens that projects the picture of a flat panel of pixels onto a screen. The screen is on the
left of the table, so the light really runs the other way. Two groups move to change the size of the
picture. It is a retrofocus lens made short for its size. Plastic lenses with aspheric surfaces do
much of the correction. From U.S. Precision Lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The object is the screen.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Aperture: see the table.
- Field: object heights up to 2550. The largest one of each position is in the table.
- Image plane: at the printed image distance of each position.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d4 | d6 | d11 | image distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 581.441 | 4.5 | -0.04 | 15244 | 2550 | 112.78 | 140.587 | 55.451 | -216.496 | 504.021 |
| 2 | 582.019 | 4.5 | -0.11 | 5997.26 | 940 | 112.82 | 143.373 | 55.451 | -176.092 | 503.946 |
| 3 | 582.486 | 4.7 | -0.16 | 4345.28 | 635 | 107.99 | 145.62 | 55.451 | -147.183 | 504.023 |
| 4 | 612.01 | 4.65 | -0.1169 | 5966.4 | 872 | 109.02 | 143.373 | 40.929 | -132 | 503.993 |
| 5 | 554.718 | 4.5 | -0.104 | 6017.35 | 982 | 112.93 | 143.373 | 70.036 | -215.74 | 504.019 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.4725 | 23 | 1.49176/57.4 | ACRYLIC, asphere |
| 2 | 268.9281 | 6.37 | air | asphere |
| 3 | 185.702 | 11 | 1.80518/25.46 | FD60 |
| 4 | 122.5292 | d4 | air |  |
| 5 | 999.8936 | 15 | 1.58913/61.25 | BACD5 |
| 6 | -280.9443 | d6 | air |  |
| 7 | infinity | 15 | air |  |
| 8 | -465.4986 | 13 | 1.60311/60.7 | BACD14 |
| 9 | -215.122 | 41.33 | air |  |
| 10 | -133.5451 | 9 | 1.49176/57.4 | ACRYLIC, asphere |
| 11 | 1999.9999 | d11 | air | asphere |
| 12 | infinity | image distance | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -7.2724E-09 | 2.0437E-12 | -4.3841E-16 | 2.1119E-20 | 2.7645E-24 | 4.6551E-31 |
| 2 | 0 | 2.5764E-08 | 4.6251E-12 | -1.0544E-15 | 1.3024E-19 | -3.7725E-24 | 3.5026E-29 |
| 10 | 0 | 1.0147E-07 | -2.0828E-11 | 8.703E-15 | -3.5103E-18 | 8.7106E-22 | -8.5534E-27 |
| 11 | 0 | 6.4862E-08 | -1.5431E-11 | 1.0319E-15 | 6.3748E-19 | -1.9275E-22 | 1.7923E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 |  | 581.441 | mm | 2.33 | printed | table of the first-order data |
| f_2 | focal length, position 2 |  | 582.019 | mm | 2.33 | printed | table of the first-order data |
| f_3 | focal length, position 3 |  | 582.486 | mm | 2.33 | printed | table of the first-order data |
| f_4 | focal length, position 4 |  | 612.01 | mm | 2.45 | printed | table of the first-order data |
| f_5 | focal length, position 5 |  | 554.718 | mm | 2.22 | printed | table of the first-order data |
| magnification_1 | magnification, position 1 |  | -0.04 |  | 0.00024 | printed | table of the first-order data |
| magnification_2 | magnification, position 2 |  | -0.11 |  | 0.00066 | printed | table of the first-order data |
| magnification_3 | magnification, position 3 |  | -0.16 |  | 0.00096 | printed | table of the first-order data |
| magnification_4 | magnification, position 4 |  | -0.1169 |  | 0.0007014 | printed | table of the first-order data |
| magnification_5 | magnification, position 5 |  | -0.104 |  | 0.000624 | printed | table of the first-order data |

## Printed but not compared

- Pupil distances, overall lengths, clear apertures, and the focal lengths of the single lenses and
  groups. See [text.md](../text.md).

## Notes

- The text cut off the last digit of the powers of ten of the term A14 of all four aspheric surfaces
  (it says E-3 and E-2). E-31, E-29, E-27 and E-25 fit the traced rays best, but E-30 for surface 1
  and E-26 for surface 10 are nearly as good.
- The patent names Schott and Hoya glasses and prints no index. The numbers are catalog values; for
  acrylic 1.49176 / 57.4 is taken, the usual value.
- The printed first-order data fit the e line (546.1 nm) to 0.01 %. At the d line, used here, the
  focal lengths differ by less than 0.1 %.
- The distances of the image are those of the best focus of the maker, with the printed shift.
- Some distances are negative. The stop is a reference plane there, not a part of the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
