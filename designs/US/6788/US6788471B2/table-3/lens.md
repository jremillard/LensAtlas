# Lithography lens for 157 nm, NA 0.75, table 3

- lens: US6788471B2/table-3
- source: US6788471B2
- example: Table 3, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.75
- wavelength_um: 0.1576
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 157 nm, by Carl Zeiss, from the patent
"Projection exposure apparatus for microlithography". All lenses are of calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 157.6 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 38.8417 from surface 1.
- Stop: surface 41.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 9.014.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -135.4093 | 7.0368 | 1.5584 |  |
| 2 | 229.3553 | 8.9677 | air |  |
| 3 | -587.1142 | 24.1492 | 1.5584 |  |
| 4 | -189.7989 | 0.5238 | air |  |
| 5 | 970.0801 | 16.5734 | 1.5584 |  |
| 6 | -192.3938 | 0.5 | air |  |
| 7 | 529.1899 | 14.9339 | 1.5584 |  |
| 8 | -311.9989 | 0.5 | air |  |
| 9 | 349.283 | 57.7213 | 1.5584 |  |
| 10 | -226.2300125784 | 0.5 | air | asphere |
| 11 | 95.5355 | 7.4216 | 1.5584 |  |
| 12 | 80.078 | 28.0759 | air |  |
| 13 | -168.2831 | 7.1651 | 1.5584 |  |
| 14 | 152.9631 | 21.9848 | air |  |
| 15 | -509.7405 | 7.3791 | 1.5584 |  |
| 16 | 170.3994 | 30.5973 | air |  |
| 17 | -163.7568 | 7.4717 | 1.5584 |  |
| 18 | -448.3540921278 | 8.7087 | air | asphere |
| 19 | -191.7537 | 15.4691 | 1.5584 |  |
| 20 | -132.1552 | 0.7751 | air |  |
| 21 | -3068.5173 | 30.2084 | 1.5584 |  |
| 22 | -207.2864 | 1.7561 | air |  |
| 23 | 452.954 | 50.9848 | 1.5584 |  |
| 24 | -302.0775 | 15.0782 | air |  |
| 25 | 184.2073 | 27.4056 | 1.5584 |  |
| 26 | -852.4844 | 2.03 | air |  |
| 27 | 193.6735 | 20.4756 | 1.5584 |  |
| 28 | 104.8016 | 25.5897 | air |  |
| 29 | -267.6202 | 7 | 1.5584 |  |
| 30 | 389.1276 | 13.8184 | air |  |
| 31 | -209.6258 | 9.8674 | 1.5584 |  |
| 32 | 219.3549 | 39.3155 | air |  |
| 33 | -112.5355 | 7.0498 | 1.5584 |  |
| 34 | 1428.0917 | 12.1163 | air |  |
| 35 | -513.983 | 18.8131 | 1.5584 |  |
| 36 | -177.1624 | 0.5025 | air |  |
| 37 | -6367.0019 | 35.7995 | 1.5584 |  |
| 38 | -217.2489 | 1.4058 | air |  |
| 39 | 10263.8608 | 28.1866 | 1.5584 |  |
| 40 | -383.6591 | 0.1919 | air |  |
| 41 | infinity | 34.5278 | air | stop |
| 42 | 3132.5342 | 14.8348 | 1.5584 |  |
| 43 | -826.3717 | 5.5342 | air |  |
| 44 | 365.226 | 38.0908 | 1.5584 |  |
| 45 | -371.2824 | 15.2812 | air |  |
| 46 | -210.6493 | 8.2553 | 1.5584 |  |
| 47 | -403.5697 | 16.7168 | air |  |
| 48 | -278.1561 | 34.9977 | 1.5584 |  |
| 49 | -213.3805 | 0.8777 | air |  |
| 50 | 170.4222 | 28.2159 | 1.5584 |  |
| 51 | 474.938 | 0.5616 | air |  |
| 52 | 135.3877 | 27.1639 | 1.5584 |  |
| 53 | 232.645 | 13.7033 | air |  |
| 54 | 783.8833581563 | 11.5043 | 1.5584 | asphere |
| 55 | 406.4696 | 0.5322 | air |  |
| 56 | 131.3181 | 75.6193 | 1.5584 |  |
| 57 | 286.5078 | 5.6921 | air |  |
| 58 | infinity | 3 | 1.5584 |  |
| 59 | infinity | 12.0003 | air |  |

The number in the material column is the index at 157.6 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -4.53266E-08 | 1.67151E-12 | -4.93581E-18 | -1.68355E-21 |
| 18 | 4.40349 | 1.38023E-08 | -2.44399E-12 | 1.81046E-17 | -7.23412E-21 |
| 54 | 0 | -2.95475E-09 | -3.47798E-13 | 1.98122E-17 | -4.57061E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.75. The one at the object is
  calculated with the magnification.
- Misprint: the radius of surface 32 is printed as 229.3549. 219.3549 is used. Only so do the
  magnification and the image distance come out right.
- Field: 17 mm x 6 mm on the wafer. Half the diagonal is 9.014 mm.
- Index of the calcium fluoride: 1.5584, the value that Carl Zeiss prints in US6683729B1. The
  magnification and the image distance follow from it.
- With this correction the path difference on the axis at NA 0.75 is 0.041 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
