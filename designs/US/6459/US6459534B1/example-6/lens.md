# Lithography lens for 193 nm, NA 0.65, example 6

- lens: US6459534B1/example-6
- source: US6459534B1
- example: Numerical example 6, in text.md
- type: lithography, lenses
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.65
- wavelength_um: 0.1934
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by Canon, from the patent
"Projection optical system and projection exposure apparatus with the same, and device manufacturing
method". All lenses are quartz glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 193.4 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 64.4 from surface 1.
- Stop: surface 27.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 21.483 | 1.56020 |  |
| 2 | -223.52 | 0.7 | air | asphere |
| 3 | 324.053 | 19.299 | 1.56020 |  |
| 4 | -353.7 | 42.878 | air |  |
| 5 | -194.376 | 11 | 1.56020 |  |
| 6 | 169.712 | 9.737 | air |  |
| 7 | infinity | 11 | 1.56020 |  |
| 8 | 176.122 | 49.836 | air | asphere |
| 9 | infinity | 22.771 | 1.56020 |  |
| 10 | -185.168 | 0.7 | air | asphere |
| 11 | 423.634 | 23.637 | 1.56020 |  |
| 12 | -244.092 | 34.286 | air |  |
| 13 | -219.694 | 11 | 1.56020 |  |
| 14 | 180.011 | 35.532 | air |  |
| 15 | -101.095 | 11 | 1.56020 | asphere |
| 16 | infinity | 36.544 | air |  |
| 17 | infinity | 41.224 | 1.56020 |  |
| 18 | -165 | 0.7 | air | asphere |
| 19 | 613.031 | 37.099 | 1.56020 |  |
| 20 | -314.522 | 0.7 | air |  |
| 21 | 155.889 | 46.421 | 1.56020 |  |
| 22 | -16193.78 | 37.763 | air |  |
| 23 | -545.453 | 11 | 1.56020 |  |
| 24 | 123.496 | 47.345 | air |  |
| 25 | -107.334 | 11 | 1.56020 | asphere |
| 26 | infinity | 0.7 | air |  |
| 27 | infinity | 22.257 | air | stop |
| 28 | infinity | 39.601 | 1.56020 |  |
| 29 | -369.755 | 32.4 | air |  |
| 30 | infinity | 31.385 | 1.56020 |  |
| 31 | -260.069 | 3.099 | air | asphere |
| 32 | 320.054 | 35.813 | 1.56020 |  |
| 33 | -1109.205 | 0.7 | air |  |
| 34 | 180 | 44.852 | 1.56020 |  |
| 35 | infinity | 0.7 | air |  |
| 36 | 118 | 45.269 | 1.56020 |  |
| 37 | 243.132 | 13.16 | air |  |
| 38 | -1170.643 | 16.269 | 1.56020 |  |
| 39 | 83.151 | 5.965 | air |  |
| 40 | 113.618 | 41.305 | 1.56020 | asphere |
| 41 | infinity | 27.47 | air |  |

The number in the material column is the index at 193.4 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.46117E-08 | -1.254678E-12 | 1.741418E-17 | -3.942618E-21 | 2.970299E-27 |
| 8 | 0 | 1.330433E-08 | 3.996524E-12 | -6.42534E-16 | 8.539215E-20 | -1.018743E-23 |
| 10 | 0 | -7.314349E-08 | -3.668407E-13 | -6.55124E-17 | -5.632962E-21 | -1.001277E-24 |
| 15 | 0 | -8.288231E-08 | 4.47004E-12 | 9.953928E-16 | 1.175441E-19 | 4.568658E-25 |
| 18 | 0 | -3.010817E-09 | 7.230562E-13 | 1.976312E-17 | 3.752192E-22 | -2.789718E-26 |
| 25 | 0 | -2.381635E-08 | 5.863091E-13 | 1.88735E-17 | -6.092378E-21 | 2.398328E-24 |
| 31 | 0 | 1.189738E-09 | 2.57927E-13 | -9.540845E-19 | 1.898098E-22 | -4.477469E-27 |
| 40 | 0 | -5.338672E-08 | 2.479306E-11 | 2.425502E-15 | -1.556929E-19 | 7.470691E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.65. The one at the object is
  calculated with the magnification.
- Misprint: the index of row 32 is printed as nothing. 1.56020, the index of the other lenses, is
  used.
- Field: the image field has a diameter of 27.3 mm.
- Last thickness: from the printed distance of 1000 mm between mask and wafer.
- With this correction the path difference on the axis at NA 0.65 is 0.012 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
