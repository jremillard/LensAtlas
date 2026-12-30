# Zoom projection lens for a pixel panel, 142.786 to 155.789 mm

- lens: US5900989A/table-4
- source: US5900989A
- example: Table 4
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
| 1 | 142.786 | 4.5 | -0.0335 | 4205.14 | 3095 | 112.89 | 11.24 | 17.4 | 53.58 | -269.58 | 503.994 |
| 2 | 148.995 | 4.5 | -0.035 | 4202.03 | 2935 | 112.84 | 11.24 | 10.27 | 60.756 | -265.987 | 503.994 |
| 3 | 155.789 | 4.54 | -0.0367 | 4197.42 | 2780 | 111.79 | 11.24 | 3 | 67.976 | -261.753 | 503.994 |
| 4 | 148.702 | 4.6 | -0.09 | 1597.88 | 1135 | 110.39 | 7.775 | 10.27 | 60.756 | -257.944 | 503.994 |
| 5 | 149.125 | 4.5 | -0.014 | 10596.5 | 7300 | 112.88 | 12.771 | 10.27 | 60.756 | -269.299 | 503.994 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.8894 | 12 | 1.49176/57.4 | ACRYLIC, asphere |
| 2 | 49.7129 | 196.6664 | air | asphere |
| 3 | 243.87 | 9 | 1.80518/25.46 | FD6 |
| 4 | infinity | d4 | air |  |
| 5 | -1257.837 | 7 | 1.83400/37.34 | NBFD10 |
| 6 | 276.8531 | d6 | air |  |
| 7 | 224.4526 | 15 | 1.48749/70.44 | FC5 |
| 8 | -95.9987 | 7 | 1.59551/39.22 | F8 |
| 9 | -156.4273 | d9 | air |  |
| 10 | 223.8968 | 11 | 1.48749/70.44 | FC5 |
| 11 | infinity | 0.3 | air |  |
| 12 | 268.1102 | 9 | 1.80518/25.46 | FD6 |
| 13 | 147.0862 | 7.3 | air |  |
| 14 | 503.3765 | 16.5 | 1.48749/70.44 | FC5 |
| 15 | -175.6372 | 7.36 | air |  |
| 16 | -105.1167 | 9 | 1.80518/25.46 | FD6 |
| 17 | -149.8025 | d17 | air |  |
| 18 | infinity | image distance | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.055E-07 | 2.9273E-11 | -6.7828E-16 | -4.5421E-19 | 5.1109E-23 | -1.8247E-27 |
| 2 | -0.6 | -2.4894E-07 | 1.5645E-11 | -1.2814E-14 | 9.9261E-18 | -2.5832E-21 | 1.9012E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 |  | 142.786 | mm | 0.571 | printed | table of the first-order data |
| f_2 | focal length, position 2 |  | 148.995 | mm | 0.596 | printed | table of the first-order data |
| f_3 | focal length, position 3 |  | 155.789 | mm | 0.623 | printed | table of the first-order data |
| f_4 | focal length, position 4 |  | 148.702 | mm | 0.595 | printed | table of the first-order data |
| f_5 | focal length, position 5 |  | 149.125 | mm | 0.597 | printed | table of the first-order data |
| magnification_1 | magnification, position 1 |  | -0.0335 |  | 0.000201 | printed | table of the first-order data |
| magnification_2 | magnification, position 2 |  | -0.035 |  | 0.00021 | printed | table of the first-order data |
| magnification_3 | magnification, position 3 |  | -0.0367 |  | 0.0002202 | printed | table of the first-order data |
| magnification_4 | magnification, position 4 |  | -0.09 |  | 0.00054 | printed | table of the first-order data |
| magnification_5 | magnification, position 5 |  | -0.014 |  | 0.0001 | printed | table of the first-order data |

## Printed but not compared

- Pupil distances, overall lengths, clear apertures, and the focal lengths of the single lenses and
  groups. See [text.md](../text.md).

## Notes

- The text cut off the last digit of the powers of ten of the term A14 (it says E-2 for both). E-27
  and E-25 are taken, as in the sister lens of table 5.
- The patent names Schott and Hoya glasses and prints no index. The numbers are catalog values; for
  acrylic 1.49176 / 57.4 is taken, the usual value.
- The printed first-order data fit the e line (546.1 nm) to 0.01 %. At the d line, used here, the
  focal lengths differ by less than 0.1 %.
- The distances of the image are those of the best focus of the maker, with the printed shift.
- Some distances are negative. The stop is a reference plane there, not a part of the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
