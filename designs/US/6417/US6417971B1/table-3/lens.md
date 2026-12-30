# Zoom projection lens for a digital chip, 100 to 200 mm

- lens: US6417971B1/table-3
- source: US6417971B1
- example: Table 3
- type: zoom projection lens
- elements: 11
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
- Stop: surface 10.
- Aperture: see the table.
- Field: object heights up to 5800. The largest one of each position is in the table.
- Image plane: at the printed image distance of each position.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d9 | d22 | image distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 100 | 3.82 | -0.01 | 9919.6 | 5800 | 58.448 | 148.33 | 1.856 | 280.004 |
| 2 | 150 | 4.41 | -0.0125 | 11963 | 4640 | 58.404 | 68.874 | 63.419 | 279.998 |
| 3 | 200 | 5 | -0.015 | 13338 | 3866.7 | 58.419 | 29.152 | 125.088 | 279.986 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | -2758.9689 | 10 | 1.49176/57.4 | ACRYLIC, asphere |
| 3 | 162.7148 | 32.41289 | air | asphere |
| 4 | 1317.9611 | 6 | 1.71300/53.83 | LAK8 |
| 5 | 71.7345 | 5.58533 | air |  |
| 6 | 106.5479 | 10.5 | 1.80518/25.43 | SF6 |
| 7 | 285.6476 | 0.2 | air |  |
| 8 | 140.6917 | 10.5 | 1.49176/57.4 | ACRYLIC, asphere |
| 9 | 226.6795 | d9 | air | asphere |
| 10 | infinity | 10 | air | stop |
| 11 | -115.7482 | 4 | 1.71300/53.83 | LAK8 |
| 12 | 372.6067 | 0.2 | air |  |
| 13 | 115.6547 | 14 | 1.64769/33.85 | SF2 |
| 14 | -160.1106 | 1 | air |  |
| 15 | -353.2545 | 6 | 1.49176/57.4 | ACRYLIC, asphere |
| 16 | -206.8843 | 5.6817 | air | asphere |
| 17 | -257.806 | 11 | 1.51680/64.17 | BK7 |
| 18 | -80.6332 | 0.5 | air |  |
| 19 | -96.1449 | 5 | 1.80518/25.43 | SF6 |
| 20 | 795.2449 | 6.88605 | air |  |
| 21 | -6516.3498 | 22 | 1.51680/64.17 | BK7 |
| 22 | -67.0669 | d22 | air |  |
| 23 | -90 | 6 | 1.49176/57.4 | ACRYLIC, asphere |
| 24 | -86.0735 | image distance | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.0424E-06 | -8.1984E-10 | 1.4501E-13 | 5.7852E-18 | -2.4707E-21 | -9.0217E-26 |
| 3 | 0 | 3.4492E-06 | -1.7946E-10 | -3.3006E-13 | 2.9306E-16 | -7.8431E-20 | 1.8517E-23 |
| 8 | 0 | -4.78E-07 | 1.0095E-10 | 7.9308E-14 | 4.261E-17 | -3.4798E-21 | -7.6237E-24 |
| 9 | 0 | -9.8746E-07 | 7.2987E-11 | 4.3678E-14 | 1.2424E-17 | 3.7489E-24 | -6.9653E-24 |
| 15 | 0 | -7.6932E-07 | -1.4655E-10 | -5.4268E-14 | 7.2357E-18 | 5.3795E-21 | -5.3761E-26 |
| 16 | 0 | 4.4139E-07 | -4.9168E-11 | 9.3095E-15 | 1.1944E-18 | -5.2487E-21 | 3.9426E-24 |
| 23 | 0 | 7.6092E-08 | 2.5927E-11 | 4.1204E-15 | 1.826E-18 | 2.8035E-21 | 1.598E-25 |
| 24 | 0 | 1.3565E-07 | 2.0958E-11 | 1.149E-14 | -7.6191E-18 | 7.3884E-21 | -8.4099E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 |  | 100.0 | mm | 0.4 | printed | table of the first-order data |
| f_2 | focal length, position 2 |  | 150.0 | mm | 0.6 | printed | table of the first-order data |
| f_3 | focal length, position 3 |  | 200.0 | mm | 0.8 | printed | table of the first-order data |
| magnification_1 | magnification, position 1 |  | -0.01 |  | 0.0001 | printed | table of the first-order data |
| magnification_2 | magnification, position 2 |  | -0.0125 |  | 0.0001 | printed | table of the first-order data |
| magnification_3 | magnification, position 3 |  | -0.015 |  | 0.0001 | printed | table of the first-order data |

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
