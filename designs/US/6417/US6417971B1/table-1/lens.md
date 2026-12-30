# Zoom projection lens for a digital chip, 21 to 41 mm

- lens: US6417971B1/table-1
- source: US6417971B1
- example: Table 1
- type: zoom projection lens
- elements: 12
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
grow. The big glass block in front of the chip stands for the prisms that split and join the colors.
Plastic lenses with aspheric surfaces do much of the correction. From U.S. Precision Lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The object is the screen.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Aperture: see the table.
- Field: object heights up to 2500. The largest one of each position is in the table.
- Image plane: at the printed image distance of each position.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d6 | d17 | image distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 21 | 2.85 | -0.005 | 4160.6 | 2500 | 20.156 | 53.901 | 2 | 10.5 |
| 2 | 31 | 2.9 | -0.005 | 6167.2 | 2500 | 20.748 | 20.228 | 18.917 | 10.5 |
| 3 | 41 | 3 | -0.005 | 8173.2 | 2500 | 20.983 | 3 | 35.978 | 10.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.2998 | 4 | 1.49176/57.4 | ACRYLIC, asphere |
| 2 | 24.4899 | 27.09795 | air | asphere |
| 3 | -85.079 | 3 | 1.71300/53.83 | LAK8 |
| 4 | 55.3261 | 0.5 | air |  |
| 5 | 47.0661 | 5 | 1.80518/25.43 | SF6 |
| 6 | 201.3419 | d6 | air |  |
| 7 | infinity | 1.99828 | air | stop |
| 8 | 211.5049 | 6 | 1.56732/42.84 | LF6 |
| 9 | -22.4657 | 2 | 1.63854/55.42 | SK18 |
| 10 | -56.6906 | 28.90509 | air |  |
| 11 | -29.6643 | 2 | 1.80518/25.43 | SF6 |
| 12 | -374.7046 | 7 | 1.48749/70.41 | FK5 |
| 13 | -42.3814 | 0.5 | air |  |
| 14 | 152.2023 | 9 | 1.58913/61.27 | SK5 |
| 15 | -43.885 | 0.5 | air |  |
| 16 | -258.2722 | 6 | 1.49176/57.4 | ACRYLIC |
| 17 | -72.151 | d17 | air | asphere |
| 18 | -975.9416 | 4 | 1.49176/57.4 | ACRYLIC, asphere |
| 19 | -165.2441 | 1 | air |  |
| 20 | infinity | 70.67 | 1.51680/64.17 | BK7 |
| 21 | infinity | 3 | 1.50847/61.19 | ZK7 |
| 22 | infinity | image distance | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.5042E-05 | -4.6111E-08 | 2.8946E-12 | 1.5904E-13 | -2.3985E-16 | 1.1367E-19 |
| 2 | 0 | 2.7558E-05 | -5.3311E-09 | -2.9095E-10 | 9.064E-13 | -7.1726E-16 | 1.7276E-19 |
| 17 | 0 | 2.201E-06 | 9.262E-10 | -1.0191E-13 | 5.803E-16 | -2.6548E-19 | 5.8635E-22 |
| 18 | 0 | -7.1025E-07 | -6.9015E-12 | 1.3363E-12 | -1.4732E-15 | -2.1087E-18 | 9.5727E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 |  | 21.0 | mm | 0.084 | printed | table of the first-order data |
| f_2 | focal length, position 2 |  | 31.0 | mm | 0.124 | printed | table of the first-order data |
| f_3 | focal length, position 3 |  | 41.0 | mm | 0.164 | printed | table of the first-order data |
| magnification_1 | magnification, position 1 |  | -0.005 |  | 0.0001 | printed | table of the first-order data |
| magnification_2 | magnification, position 2 |  | -0.005 |  | 0.0001 | printed | table of the first-order data |
| magnification_3 | magnification, position 3 |  | -0.005 |  | 0.0001 | printed | table of the first-order data |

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
