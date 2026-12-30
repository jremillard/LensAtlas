# Zoom projection lens for a digital chip, 322.41 to 634.64 mm

- lens: US6417971B1/table-5
- source: US6417971B1
- example: Table 5
- type: zoom projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens that projects the picture of a small LCD or mirror chip onto a screen. The screen is on
the left of the table, so the light really runs the other way. Two groups move to change the size of
the picture. A weak lens of plastic near the chip corrects color errors and lets the zoom range
grow. Plastic lenses with aspheric surfaces do much of the correction. From U.S. Precision Lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The object is the screen.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 23.
- Aperture: see the table.
- Field: object heights up to 5500. The largest one of each position is in the table.
- Image plane: at the printed image distance of each position.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d5 | d11 | d19 | image distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 322.41 | 4.5 | -0.02 | 16047 | 5500 | 109.917 | 42.651 | 193.998 | 40.683 | 490 |
| 2 | 480.94 | 4.5 | -0.02 | 24147 | 5500 | 109.944 | 104.114 | 86.943 | 86.275 | 490.003 |
| 3 | 634.64 | 5.13 | -0.02 | 32148 | 5500 | 95.868 | 99.122 | 12 | 166.21 | 490.011 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6.09264 | air |  |
| 2 | 469.1296 | 12 | 1.62004/36.37 | F2 |
| 3 | 176.4976 | 0.5 | air |  |
| 4 | 152.1949 | 42.83528 | 1.49176/57.4 | ACRYLIC, asphere |
| 5 | -1177.083 | d5 | air |  |
| 6 | 881.8484 | 15 | 1.49176/57.4 | ACRYLIC, asphere |
| 7 | 112.3877 | 32.37052 | air |  |
| 8 | -176.4906 | 14 | 1.49176/57.4 | ACRYLIC, asphere |
| 9 | -34734.4229 | 1 | air | asphere |
| 10 | 234.1772 | 13 | 1.76182/26.53 | SF14 |
| 11 | 867.4759 | d11 | air |  |
| 12 | 141.065 | 23 | 1.48749/70.41 | FK5 |
| 13 | -467.6623 | 0.5 | air |  |
| 14 | 161.7719 | 14 | 1.69350/53.32 | LAK13 |
| 15 | 500.3741 | 10.45864 | air |  |
| 16 | -465.6965 | 7 | 1.62004/36.37 | F2 |
| 17 | 113.047 | 11.91093 | air |  |
| 18 | 716.9085 | 15 | 1.48749/70.41 | FK5 |
| 19 | -261.1313 | d19 | air |  |
| 20 | -131.985 | 16 | 1.49176/57.4 | ACRYLIC |
| 21 | -135.9592 | 1 | air | asphere |
| 22 | infinity | -150 | air |  |
| 23 | infinity | image distance | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0 | -1.1309E-08 | -2.1131E-13 | -7.7869E-17 | 1.0282E-20 | -8.63E-25 | 2.3371E-29 |
| 6 | 0 | 3.2299E-08 | 9.2468E-13 | 2.3854E-16 | 2.9361E-20 | -3.8454E-24 | 9.6267E-28 |
| 8 | 0 | 2.8793E-09 | -1.1965E-11 | 9.0379E-17 | -1.6077E-19 | -9.5758E-23 | 1.7893E-26 |
| 9 | 0 | 3.7715E-08 | -5.1432E-12 | -2.647E-16 | 6.8702E-21 | -2.0528E-23 | 7.7139E-27 |
| 21 | 0 | 1.3255E-08 | 3.4416E-12 | -8.6612E-16 | 1.071E-19 | -5.6243E-24 | 8.4682E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 |  | 322.41 | mm | 1.29 | printed | table of the first-order data |
| f_2 | focal length, position 2 |  | 480.94 | mm | 1.92 | printed | table of the first-order data |
| f_3 | focal length, position 3 |  | 634.64 | mm | 2.54 | printed | table of the first-order data |
| magnification_1 | magnification, position 1 |  | -0.02 |  | 0.00012 | printed | table of the first-order data |
| magnification_2 | magnification, position 2 |  | -0.02 |  | 0.00012 | printed | table of the first-order data |
| magnification_3 | magnification, position 3 |  | -0.02 |  | 0.00012 | printed | table of the first-order data |

## Printed but not compared

- Pupil distances, overall lengths, clear apertures, and the focal lengths of the single lenses and
  groups. See [text.md](../text.md).

## Notes

- The patent names Schott and Hoya glasses and prints no index. The numbers are catalog values; for
  acrylic 1.49176 / 57.4 is taken, the usual value.
- The printed first-order data fit the e line (546.1 nm) to 0.01 %. At the d line, used here, the
  focal lengths differ by less than 0.1 %.
- The distances of the image are those of the best focus of the maker, with the printed shift.
- Some distances are negative. The stop is a reference plane there, not a part of the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
