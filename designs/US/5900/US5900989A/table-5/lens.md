# Zoom projection lens for a pixel panel, 142.22 to 155.824 mm

- lens: US5900989A/table-5
- source: US5900989A
- example: Table 5
- type: zoom projection lens
- elements: 9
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
- Stop: surface 18.
- Aperture: see the table.
- Field: object heights up to 7300. The largest one of each position is in the table.
- Image plane: at the printed image distance of each position.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d4 | d6 | d9 | d17 | image distance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 142.22 | 4.5 | -0.0333 | 4205.2 | 3110 | 112.95 | 11.518 | 20.76 | 48.23 | -249.99 | 504.035 |
| 2 | 149.045 | 4.5 | -0.035 | 4200.19 | 2935 | 112.89 | 11.518 | 11.522 | 57.514 | -245.654 | 504.035 |
| 3 | 155.824 | 4.54 | -0.0367 | 4195.98 | 2782 | 111.85 | 11.518 | 3 | 65.983 | -241.09 | 504.035 |
| 4 | 148.714 | 4.6 | -0.09 | 1594.6 | 1135 | 110.42 | 7.775 | 11.522 | 57.514 | -237.388 | 504.035 |
| 5 | 149.198 | 4.5 | -0.014 | 10598.6 | 7300 | 112.95 | 13.252 | 11.522 | 57.514 | -249.113 | 504.035 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.1783 | 12 | 1.49176/57.4 | ACRYLIC, asphere |
| 2 | 51.288 | 224.88409 | air | asphere |
| 3 | 246.8481 | 9 | 1.80518/25.46 | FD6 |
| 4 | infinity | d4 | air |  |
| 5 | infinity | 7 | 1.83400/37.34 | NBFD10 |
| 6 | 252.9223 | d6 | air |  |
| 7 | 273.0633 | 17 | 1.48749/70.44 | FC5 |
| 8 | -114.4438 | 7 | 1.62004/36.37 | F2 |
| 9 | -179.9972 | d9 | air |  |
| 10 | 103.74 | 22 | 1.48749/70.44 | FC5 |
| 11 | -483.1217 | 0.3 | air |  |
| 12 | infinity | 9 | 1.78590/43.93 | NBFD11 |
| 13 | 102.3704 | 8.6 | air |  |
| 14 | 199.2325 | 26.5 | 1.49700/81.61 | FCD1 |
| 15 | -95.2652 | 1.2 | air |  |
| 16 | -90.2695 | 8.5 | 1.78590/43.93 | NBFD11 |
| 17 | -207.3439 | d17 | air |  |
| 18 | infinity | image distance | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.228E-07 | 3.3804E-11 | -6.7708E-16 | -4.3472E-19 | 4.8435E-23 | -1.5927E-27 |
| 2 | -0.6 | -3.1725E-07 | 5.6735E-12 | -1.3489E-14 | 1.0145E-17 | -2.6514E-21 | 2.0405E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 |  | 142.22 | mm | 0.569 | printed | table of the first-order data |
| f_2 | focal length, position 2 |  | 149.045 | mm | 0.596 | printed | table of the first-order data |
| f_3 | focal length, position 3 |  | 155.824 | mm | 0.623 | printed | table of the first-order data |
| f_4 | focal length, position 4 |  | 148.714 | mm | 0.595 | printed | table of the first-order data |
| f_5 | focal length, position 5 |  | 149.198 | mm | 0.597 | printed | table of the first-order data |
| magnification_1 | magnification, position 1 |  | -0.0333 |  | 0.0001998 | printed | table of the first-order data |
| magnification_2 | magnification, position 2 |  | -0.035 |  | 0.00021 | printed | table of the first-order data |
| magnification_3 | magnification, position 3 |  | -0.0367 |  | 0.0002202 | printed | table of the first-order data |
| magnification_4 | magnification, position 4 |  | -0.09 |  | 0.00054 | printed | table of the first-order data |
| magnification_5 | magnification, position 5 |  | -0.014 |  | 0.0001 | printed | table of the first-order data |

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
