# Zoom projection lens for a digital chip, 21.071 to 40.544 mm

- lens: US6417971B1/table-2
- source: US6417971B1
- example: Table 2
- type: zoom projection lens
- elements: 13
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
- Stop: surface 6.
- Aperture: see the table.
- Field: object heights up to 2500. The largest one of each position is in the table.
- Image plane: at the printed image distance of each position.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d5 | d18 | image distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 21.071 | 2.7 | -0.005 | 4179.1 | 2500 | 21.466 | 53.893 | 2 | 10.5 |
| 2 | 31.005 | 2.85 | -0.005 | 6171.7 | 2500 | 21.493 | 22.123 | 21.249 | 10.501 |
| 3 | 40.544 | 3 | -0.02 | 2002.6 | 625 | 21.492 | 6.488 | 40.981 | 10.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.9903 | 4 | 1.49176/57.4 | ACRYLIC, asphere |
| 2 | 23.9903 | 20.98199 | air | asphere |
| 3 | -80.1623 | 3 | 1.77250/49.62 | TAF1 |
| 4 | 56.3974 | 5 | 1.84666/23.83 | SF57 |
| 5 | -725.7978 | d5 | air |  |
| 6 | infinity | 3.02983 | air | stop |
| 7 | 68.8076 | 2 | 1.65844/50.88 | SSK5 |
| 8 | 33.5003 | 6 | 1.58144/40.85 | LF5 |
| 9 | -125.9711 | 26.4973 | air |  |
| 10 | -27.8264 | 2 | 1.78472/25.76 | SF11 |
| 11 | -1505.615 | 7 | 1.48749/70.41 | FK5 |
| 12 | -40.8821 | 0.5 | air |  |
| 13 | -528.5488 | 6 | 1.56883/56.13 | BAK4 |
| 14 | -55.4622 | 0.2 | air |  |
| 15 | -528.5488 | 6 | 1.56883/56.13 | BAK4 |
| 16 | -55.4622 | 0.5 | air |  |
| 17 | -120 | 5 | 1.49176/57.4 | ACRYLIC, asphere |
| 18 | -69.2027 | d18 | air | asphere |
| 19 | infinity | 4 | 1.49176/57.4 | ACRYLIC, asphere |
| 20 | -144.0249 | 1 | air | asphere |
| 21 | infinity | 70.67 | 1.51680/64.17 | BK7 |
| 22 | infinity | 3 | 1.50847/61.19 | ZK7 |
| 23 | infinity | image distance | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.4196E-05 | -3.1124E-08 | 7.217E-12 | 1.406E-13 | -2.5612E-16 | 1.3642E-19 |
| 2 | 0 | 1.1526E-05 | 9.3457E-10 | -2.7899E-10 | 9.4564E-13 | -4.6984E-16 | -1.0955E-18 |
| 17 | 0 | -7.0619E-07 | 1.5712E-11 | -2.0515E-13 | 2.1405E-15 | 6.455E-18 | -3.2905E-20 |
| 18 | 0 | 2.0465E-07 | -5.1086E-10 | 2.0254E-12 | 3.0081E-15 | -1.0258E-17 | -6.5138E-21 |
| 19 | 0 | -1.2834E-06 | -3.3184E-10 | 3.1373E-12 | 5.1744E-16 | 1.4226E-17 | 7.0676E-20 |
| 20 | 0 | -1.9866E-07 | 9.8049E-10 | -2.7704E-13 | 2.2504E-15 | 1.6525E-17 | 8.5178E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 |  | 21.071 | mm | 0.0843 | printed | table of the first-order data |
| f_2 | focal length, position 2 |  | 31.005 | mm | 0.124 | printed | table of the first-order data |
| f_3 | focal length, position 3 |  | 40.544 | mm | 0.162 | printed | table of the first-order data |
| magnification_1 | magnification, position 1 |  | -0.005 |  | 0.0001 | printed | table of the first-order data |
| magnification_2 | magnification, position 2 |  | -0.005 |  | 0.0001 | printed | table of the first-order data |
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
