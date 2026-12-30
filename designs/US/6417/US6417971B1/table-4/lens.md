# Zoom projection lens for a digital chip, 170.95 to 330.97 mm

- lens: US6417971B1/table-4
- source: US6417971B1
- example: Table 4
- type: zoom projection lens
- elements: 9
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
- Field: object heights up to 10890. The largest one of each position is in the table.
- Image plane: at the printed image distance of each position.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d7 | d16 | image distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 170.95 | 3.7 | -0.01 | 16973 | 10890 | 103.695 | 196.719 | 60.449 | 316.956 |
| 2 | 246.95 | 4.35 | -0.015 | 16413 | 7260 | 103.446 | 94.237 | 138.001 | 316.993 |
| 3 | 330.97 | 5.05 | -0.02 | 16578 | 5445 | 103.87 | 35.717 | 224.093 | 317.058 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 17.00229 | air |  |
| 2 | 237.1932 | 15 | 1.49176/57.4 | ACRYLIC, asphere |
| 3 | 90.859 | 82.32077 | air | asphere |
| 4 | -247.2009 | 10 | 1.49176/57.4 | ACRYLIC, asphere |
| 5 | 529.5923 | 0.5 | air |  |
| 6 | 187.5174 | 13 | 1.80518/25.43 | SF6 |
| 7 | 348.1046 | d7 | air |  |
| 8 | 221.8899 | 12 | 1.49176/57.4 | ACRYLIC, asphere |
| 9 | 1611.4189 | 31.52 | air | asphere |
| 10 | infinity | 31.51422 | air | stop |
| 11 | -272.3091 | 7 | 1.75520/27.58 | SF4 |
| 12 | 2233.7061 | 0.5 | air |  |
| 13 | 388.2929 | 29 | 1.51680/64.17 | BK7 |
| 14 | -117.0573 | 0.5 | air |  |
| 15 | -534.1219 | 12 | 1.49176/57.4 | ACRYLIC, asphere |
| 16 | -489.5588 | d16 | air | asphere |
| 17 | -193.4819 | 14 | 1.49176/57.4 | ACRYLIC, asphere |
| 18 | -124.8392 | 0.5 | air | asphere |
| 19 | -168.382 | 8 | 1.62004/36.37 | F2 |
| 20 | -286.9523 | image distance | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.5251E-08 | 3.229E-12 | -4.3225E-17 | 2.0451E-20 | -4.9581E-24 | 2.7651E-28 |
| 3 | 0 | -4.1104E-08 | -7.3823E-13 | 9.6994E-17 | 6.1436E-20 | -9.4222E-24 | -3.0426E-27 |
| 4 | 0 | -3.8044E-08 | -1.9972E-12 | 1.1467E-15 | -1.8033E-19 | -7.736E-24 | 1.8761E-27 |
| 8 | 0 | -7.9932E-08 | 1.6498E-13 | -8.3436E-15 | 3.5489E-18 | -5.8447E-22 | 3.805E-26 |
| 9 | 0 | 8.5788E-09 | -6.5729E-12 | 1.6655E-15 | 4.1854E-19 | -2.8205E-23 | 8.6648E-28 |
| 15 | 0 | -1.1719E-07 | 1.0781E-11 | -2.3805E-16 | 3.9958E-19 | -1.1846E-22 | 9.4444E-27 |
| 16 | 0 | -4.616E-08 | 9.1968E-12 | 1.8379E-15 | -2.1439E-19 | -2.083E-23 | 3.533E-27 |
| 17 | 0 | 2.7832E-08 | 6.0546E-12 | 2.1169E-15 | 2.8769E-19 | 1.4529E-24 | -1.8868E-28 |
| 18 | 0 | 6.0329E-08 | 9.0569E-12 | 9.7519E-16 | 3.0046E-19 | 4.1042E-23 | -2.7867E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 |  | 170.95 | mm | 0.684 | printed | table of the first-order data |
| f_2 | focal length, position 2 |  | 246.95 | mm | 0.988 | printed | table of the first-order data |
| f_3 | focal length, position 3 |  | 330.97 | mm | 1.32 | printed | table of the first-order data |
| magnification_1 | magnification, position 1 |  | -0.01 |  | 0.0001 | printed | table of the first-order data |
| magnification_2 | magnification, position 2 |  | -0.015 |  | 0.0001 | printed | table of the first-order data |
| magnification_3 | magnification, position 3 |  | -0.02 |  | 0.00012 | printed | table of the first-order data |

## Printed but not compared

- Pupil distances, overall lengths, clear apertures, and the focal lengths of the single lenses and
  groups. See [text.md](../text.md).

## Notes

- The table prints the stop only in the first-order data, 31.52 after surface 9. It is row 10 here,
  so the later surfaces have a number one higher than in the patent.
- The patent names Schott and Hoya glasses and prints no index. The numbers are catalog values; for
  acrylic 1.49176 / 57.4 is taken, the usual value.
- The printed first-order data fit the e line (546.1 nm) to 0.01 %. At the d line, used here, the
  focal lengths differ by less than 0.1 %.
- The distances of the image are those of the best focus of the maker, with the printed shift.
- Some distances are negative. The stop is a reference plane there, not a part of the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
