# Zoom projection lens for a pixel panel, 542.999 to 706.65 mm

- lens: US5900989A/table-2
- source: US5900989A
- example: Table 2
- type: zoom projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens that projects the picture of a flat panel of pixels onto a screen. The screen is on the
left of the table, so the light really runs the other way. Two groups move to change the size of the
picture. It is a retrofocus lens made short for its size. A Fresnel lens behind the zoom lens
belongs to the table. Plastic lenses with aspheric surfaces do much of the correction. From U.S.
Precision Lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The object is the screen.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Aperture: see the table.
- Field: object heights up to 3710. The largest one of each position is in the table.
- Image plane: at the printed image distance of each position.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d4 | d6 | d10 | image distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 627.485 | 4 | -0.11 | 5200.63 | 1350 | 80.981 | 115.081 | 56.378 | -37.017 | 9.999 |
| 2 | 542.999 | 4 | -0.04 | 13225.3 | 3710 | 81.007 | 111.879 | 56.378 | -74.519 | 9.992 |
| 3 | 706.65 | 4.3 | -0.16 | 3769.4 | 925 | 75.241 | 116.995 | 56.378 | -9.88 | 9.995 |
| 4 | 670.653 | 4.4 | -0.1157 | 5185.62 | 1291 | 73.704 | 115.081 | 46 | -4.75 | 10.009 |
| 5 | 565.174 | 4.1 | -0.101 | 5239.96 | 1471 | 78.86 | 115.081 | 75 | -88 | 10.093 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.9605 | 45 | 1.49176/57.4 | ACRYLIC, asphere |
| 2 | 348.1941 | 8.62976 | air | asphere |
| 3 | 230.1574 | 13 | 1.80518/25.46 | FD60 |
| 4 | 136.5336 | d4 | air |  |
| 5 | 521.2834 | 23 | 1.48749/70.44 | FC5 |
| 6 | -217.2857 | d6 | air |  |
| 7 | -401.1839 | 11 | 1.53172/48.84 | FEL6 |
| 8 | -185.1807 | 27.793 | air |  |
| 9 | -128.3218 | 8 | 1.49176/57.4 | ACRYLIC, asphere |
| 10 | 2115.1861 | d10 | air |  |
| 11 | infinity | 321.37 | air | stop |
| 12 | infinity | 2 | 1.49176/57.4 | ACRYLIC |
| 13 | -145.176 | image distance | air | Fresnel surface, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.5457E-08 | 3.056E-12 | -3.7466E-16 | 1.1699E-20 | 2.0202E-24 | -1.0151E-28 |
| 2 | 0 | 2.4531E-08 | 9.8359E-12 | -1.979E-15 | 2.645E-19 | -1.5527E-23 | 3.4627E-28 |
| 9 | 0 | 4.3896E-08 | -6.3309E-11 | 9.1509E-14 | -6.5759E-17 | 2.3749E-20 | -3.388E-24 |
| 13 | -1 | -2.9975E-09 | 1.163E-14 | -2.8304E-20 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 |  | 627.485 | mm | 2.51 | printed | table of the first-order data |
| f_2 | focal length, position 2 |  | 542.999 | mm | 2.17 | printed | table of the first-order data |
| f_3 | focal length, position 3 |  | 706.65 | mm | 2.83 | printed | table of the first-order data |
| f_4 | focal length, position 4 |  | 670.653 | mm | 2.68 | printed | table of the first-order data |
| f_5 | focal length, position 5 |  | 565.174 | mm | 2.26 | printed | table of the first-order data |
| magnification_1 | magnification, position 1 |  | -0.11 |  | 0.00066 | printed | table of the first-order data |
| magnification_2 | magnification, position 2 |  | -0.04 |  | 0.00024 | printed | table of the first-order data |
| magnification_3 | magnification, position 3 |  | -0.16 |  | 0.00096 | printed | table of the first-order data |
| magnification_4 | magnification, position 4 |  | -0.1157 |  | 0.0006942 | printed | table of the first-order data |
| magnification_5 | magnification, position 5 |  | -0.101 |  | 0.000606 | printed | table of the first-order data |

## Printed but not compared

- Pupil distances, overall lengths, clear apertures, and the focal lengths of the single lenses and
  groups. See [text.md](../text.md).

## Notes

- The thickness of surface 9 is printed as "- 8.00000". The dash is no minus: with +8 the printed
  focal length of this lens, -244.73, and of the whole come out.
- The object distance of position 4 is hard to read in the text ("-51#5.62"). 5185.62 is the printed
  overall length less the printed length of the lens.
- On the axis the traced rays miss a common point by about 15 wavelengths, several times more than
  in the sister lenses. No single changed aspheric term cures it, so the table stays as printed.
- The patent names Schott and Hoya glasses and prints no index. The numbers are catalog values; for
  acrylic 1.49176 / 57.4 is taken, the usual value.
- The printed first-order data fit the e line (546.1 nm) to 0.01 %. At the d line, used here, the
  focal lengths differ by less than 0.1 %.
- The distances of the image are those of the best focus of the maker, with the printed shift.
- Some distances are negative. The stop is a reference plane there, not a part of the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
