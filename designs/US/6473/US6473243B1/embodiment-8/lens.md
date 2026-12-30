# Lithography lens with mirrors, 157 nm, NA 0.75, table 8

- lens: US6473243B1/embodiment-8
- source: US6473243B1
- example: Table 8, in text.md
- type: lithography, mirrors and lenses
- elements: 16
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.2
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

- Object at a distance of 74.695 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.15.
- Field: image heights up to 9.75.
- Image: surface 34, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -122.0212 | 20 | 1.559238 |  |
| 2 | even asphere | -426.3504 | 11.7819 | air |  |
| 3 | sphere | -170.7647 | 31.8207 | 1.559238 |  |
| 4 | sphere | -112.7426 | 1 | air |  |
| 5 | sphere | 677.6138 | 30.9654 | 1.559238 |  |
| 6 | even asphere | -267.5441 | 312.5891 | air |  |
| 7 | even asphere | -457.1505 | 25 | 1.559238 |  |
| 8 | sphere | -136.1132 | 1 | air |  |
| 9 | sphere | 371.1954 | 40 | 1.559238 |  |
| 10 | even asphere | 90.1479 | 33.3921 | air |  |
| 11 | sphere | infinity | 14.7189 | air | stop |
| 12 | even asphere | 81.7494 | 31.6956 | 1.559238 |  |
| 13 | sphere | -183.7422 | 11.6085 | air |  |
| 14 | even asphere | -78.5623 | 20 | 1.559238 |  |
| 15 | sphere | -139.7036 | 16.2402 | air |  |
| 16 | even asphere | 164.6923 | 27.8376 | 1.559238 |  |
| 17 | sphere | -179.35 | 4.804 | air |  |
| 18 | even asphere | -126.8087 | 20 | 1.559238 |  |
| 19 | sphere | 835.6533 | 1.0142 | air |  |
| 20 | sphere | 527.3214 | 30 | 1.559238 |  |
| 21 | even asphere | 471.2666 | 68.6599 | air |  |
| 22 | sphere | -393.2785 | 39.0529 | 1.559238 |  |
| 23 | sphere | -162.7512 | 5.1881 | air |  |
| 24 | even asphere | -371.2256 | 39.8874 | 1.559238 |  |
| 25 | sphere | -127.4034 | 1 | air |  |
| 26 | sphere | 124.0028 | 20 | 1.559238 |  |
| 27 | sphere | 6784.0168 | 72.8779 | air |  |
| 28 | sphere | -236.1546 | 20 | 1.559238 |  |
| 29 | sphere | 90.5253 | 10 | air |  |
| 30 | sphere | 425.4284 | 280.1707 | air |  |
| 31 | sphere | -3000 | -280.1707 | mirror | mirror |
| 32 | sphere | 425.4284 | 280.1707 | mirror | mirror |
| 33 | sphere | -3000 | 13 | air |  |
| 34 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.6 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 9.6251E-08 | 4.0983E-12 | -1.1849E-16 | -6.65E-20 | 4.802E-24 |
| 6 | 0 | -3.3841E-08 | -1.4196E-12 | -3E-17 | 3.63E-21 | -9.7759E-26 |
| 7 | 0 | -6.0739E-07 | 1.1163E-11 | -2.1261E-15 | -2.42E-19 | 6.4066E-25 |
| 10 | 0 | -8.5414E-07 | 7.9335E-12 | 1.243E-15 | -5.82E-19 | -2.3671E-23 |
| 12 | 0 | -4.7617E-07 | -2.5968E-11 | -4.851E-15 | -5.94E-19 | -7.0871E-23 |
| 14 | 0 | 1.952E-08 | 4.6563E-11 | 7.8448E-15 | -1.83E-18 | 2.1847E-22 |
| 16 | 0 | 1.1464E-07 | -1.5979E-11 | -9.7522E-15 | 1.03E-18 | -4.2695E-22 |
| 18 | 0 | -1.0844E-07 | 7.1372E-12 | 1.768E-14 | -4.12E-18 | 3.4001E-22 |
| 21 | 0 | 1.3727E-07 | 2.1789E-12 | 3.8522E-15 | -3.43E-18 | 5.1822E-22 |
| 24 | 0 | -6.8599E-08 | -8.42E-13 | -1.446E-16 | 1.8E-20 | 1.3348E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.2 |  | 0.0008 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: the blur is 3 to 5 um over the field. A10 of surface 16 is printed with three digits
  only, which may be the reason.
- Aperture: the patent gives the numerical aperture at the image, 0.75. The one at the object is
  calculated with the magnification.
- Magnification: the head of the table prints 1/4. The table gives 1/5.
- With NA 0.75 the path difference on the axis is 1.8 wavelengths. The terms A10 of the aspheric
  surfaces are printed with three digits only. Half a unit in the last digit of one of them changes
  the path difference by up to 1.1 wavelengths, which explains it.
- The table was read by an AI from the text of the patent and traced before it was taken.
