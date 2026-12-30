# Zoom projection lens for a pixel panel, 320.597 to 388.269 mm

- lens: US5900989A/table-1
- source: US5900989A
- example: Table 1
- type: zoom projection lens
- elements: 7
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
- Stop: surface 14.
- Aperture: see the table.
- Field: object heights up to 3901. The largest one of each position is in the table.
- Image plane: at the printed image distance of each position.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d9 | d13 | image distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 363.715 | 3.93 | -0.11 | 3229.58 | 1360 | 82.432 | 5.227 | -69.256 | 9.957 |
| 2 | 334.551 | 3.93 | -0.04 | 8319.72 | 3750 | 82.572 | 5.227 | -92.613 | 9.99 |
| 3 | 388.269 | 4.15 | -0.16 | 2322.07 | 935 | 77.947 | 5.227 | -52.312 | 9.935 |
| 4 | 320.597 | 3.93 | -0.0384 | 8331.49 | 3901 | 82.662 | 14.7 | -116.47 | 9.997 |
| 5 | 342.287 | 3.93 | -0.0409 | 8312.39 | 3672 | 82.524 | 0.777 | -80.14 | 9.993 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5 | air |  |
| 2 | 83.1719 | 13 | 1.65844/50.85 | BACED5 |
| 3 | 233.9264 | 13.33 | air |  |
| 4 | -485.5457 | 6.47 | 1.64769/33.84 | FD2 |
| 5 | 105.3363 | 25.75 | air |  |
| 6 | 154.1888 | 10 | 1.49176/57.4 | ACRYLIC, asphere |
| 7 | 174.3731 | 2 | air | asphere |
| 8 | 284.2298 | 14.7 | 1.58913/61.25 | BACD5 |
| 9 | -139.0179 | d9 | air |  |
| 10 | -585.4332 | 11.69 | 1.49176/57.4 | ACRYLIC, asphere |
| 11 | -164.0203 | 15.47 | air |  |
| 12 | -131.3993 | 7.79 | 1.49176/57.4 | ACRYLIC, asphere |
| 13 | 452.6431 | d13 | air | asphere |
| 14 | infinity | 321.37 | air | stop |
| 15 | infinity | 2 | 1.49176/57.4 | ACRYLIC |
| 16 | -145.176 | image distance | air | Fresnel surface, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | -7.045E-07 | -1.4118E-11 | -4.6437E-14 | 2.0991E-17 | -8.3654E-21 | 1.8668E-24 |
| 7 | 0 | -5.8899E-07 | 1.3633E-12 | 5.5836E-14 | -8.2367E-17 | 3.4781E-20 | -4.8293E-24 |
| 10 | 0 | -4.2671E-08 | 2.3388E-10 | -1.2627E-13 | 6.6272E-17 | -2.364E-20 | 3.6813E-24 |
| 12 | 0 | -5.3253E-07 | -1.0642E-10 | 3.9159E-14 | -9.0601E-18 | 6.1443E-21 | -1.7273E-24 |
| 13 | 0 | -4.8337E-07 | 1.0322E-10 | -3.0287E-14 | 1.756E-17 | -4.5633E-21 | 3.8509E-25 |
| 16 | -1 | -2.9975E-09 | 1.163E-14 | -2.8304E-20 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 |  | 363.715 | mm | 1.45 | printed | table of the first-order data |
| f_2 | focal length, position 2 |  | 334.551 | mm | 1.34 | printed | table of the first-order data |
| f_3 | focal length, position 3 |  | 388.269 | mm | 1.55 | printed | table of the first-order data |
| f_4 | focal length, position 4 |  | 320.597 | mm | 1.28 | printed | table of the first-order data |
| f_5 | focal length, position 5 |  | 342.287 | mm | 1.37 | printed | table of the first-order data |
| magnification_1 | magnification, position 1 |  | -0.11 |  | 0.00066 | printed | table of the first-order data |
| magnification_2 | magnification, position 2 |  | -0.04 |  | 0.00024 | printed | table of the first-order data |
| magnification_3 | magnification, position 3 |  | -0.16 |  | 0.00096 | printed | table of the first-order data |
| magnification_4 | magnification, position 4 |  | -0.0384 |  | 0.0002304 | printed | table of the first-order data |
| magnification_5 | magnification, position 5 |  | -0.0409 |  | 0.0002454 | printed | table of the first-order data |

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
