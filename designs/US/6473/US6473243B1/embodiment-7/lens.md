# Lithography lens with mirrors, 157 nm, NA 0.75, table 7

- lens: US6473243B1/embodiment-7
- source: US6473243B1
- example: Table 7, in text.md
- type: lithography, mirrors and lenses
- elements: 16
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.75
- wavelength_um: 0.1576
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 157 nm, by Nikon, from the patent
"Catadioptric imaging system and a projection exposure apparatus provided with said imaging system".
Two mirrors with a hole in the middle fold the light on one straight axis. The light passes some
surfaces near the mirrors more than once, and the table lists each pass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 157.6 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 97.4647 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 8.2.
- Image: surface 34, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -133.8316 | 35 | 1.559238 |  |
| 2 | even asphere | -116.4714 | 1 | air |  |
| 3 | sphere | -554.1774 | 20.5256 | 1.559238 |  |
| 4 | sphere | -213.725 | 25.1023 | air |  |
| 5 | sphere | -261.9616 | 20.0289 | 1.559238 |  |
| 6 | even asphere | -168.6391 | 200.3246 | air |  |
| 7 | even asphere | -96.4098 | 25 | 1.559238 |  |
| 8 | sphere | -163.9518 | 5.8731 | air |  |
| 9 | sphere | 782.1145 | 40 | 1.559238 |  |
| 10 | sphere | -194.0414 | 1.1373 | air |  |
| 11 | sphere | infinity | 20.6498 | air | stop |
| 12 | even asphere | 104.9826 | 24.2585 | 1.559238 |  |
| 13 | sphere | -1294.5816 | 10.7993 | air |  |
| 14 | sphere | -152.5389 | 20 | 1.559238 |  |
| 15 | sphere | -858.7147 | 38.4039 | air |  |
| 16 | even asphere | 798.252 | 20.1464 | 1.559238 |  |
| 17 | sphere | 198.7615 | 4.1296 | air |  |
| 18 | even asphere | 261.7539 | 29.0815 | 1.559238 |  |
| 19 | sphere | -501.0834 | 63.3677 | air |  |
| 20 | sphere | 3299.4456 | 30 | 1.559238 |  |
| 21 | even asphere | 360.6533 | 39.6971 | air |  |
| 22 | sphere | 1401.8392 | 34.4568 | 1.559238 |  |
| 23 | sphere | -170.8148 | 5.9831 | air |  |
| 24 | even asphere | 266.5085 | 24.4029 | 1.559238 |  |
| 25 | sphere | -370.3218 | 38.2791 | air |  |
| 26 | sphere | 255.6101 | 39.9997 | 1.559238 |  |
| 27 | sphere | -1343.1549 | 49.5384 | air |  |
| 28 | sphere | -142.9084 | 21.2041 | 1.559238 |  |
| 29 | sphere | 112.3957 | 14.2675 | air |  |
| 30 | sphere | 427.9297 | 284.4437 | air |  |
| 31 | sphere | -3734.1426 | -284.4437 | mirror | mirror |
| 32 | sphere | 427.9297 | 284.4437 | mirror | mirror |
| 33 | sphere | -3734.1426 | 13.3911 | air |  |
| 34 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.6 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.4338E-08 | 1.4821E-12 | 2.834E-16 | 1.0465E-21 | 2.3982E-24 |
| 6 | 0 | -3.1895E-08 | 1.5252E-12 | -1.5642E-16 | 1.0493E-20 | -7.279E-25 |
| 7 | 0 | -1.8862E-07 | -2.5593E-12 | -1.2889E-15 | 1.3308E-19 | 2.2662E-23 |
| 12 | 0 | -1.7279E-07 | -2.6931E-11 | -2.7058E-15 | -2.7673E-19 | -8.2067E-23 |
| 16 | 0 | -7.8055E-08 | 2.4611E-11 | -3.3373E-15 | -5.8685E-19 | 6.5684E-23 |
| 18 | 0 | 1.4844E-08 | -1.7927E-11 | 3.0001E-15 | 3.4128E-19 | -7.3746E-23 |
| 21 | 0 | 9.0882E-08 | -1.6366E-12 | 1.4369E-16 | -9.1173E-20 | 4.3321E-24 |
| 24 | 0 | 1.3982E-08 | 2.9315E-13 | 8.0049E-17 | -2.5823E-20 | 1.2241E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.75. The one at the object is
  calculated with the magnification.
- Misprint: the thickness of row 6 is printed as 20.3246. 200.3246 is used. Only so do the
  magnification and the image distance follow.
- With this correction the path difference on the axis at NA 0.75 is 0.0093 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
