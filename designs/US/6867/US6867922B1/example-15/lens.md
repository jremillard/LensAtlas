# Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 15

- lens: US6867922B1/example-15
- source: US6867922B1
- example: Numerical Example 15, FIG. 43, in text.md
- type: lithography, lenses
- elements: 20
- surfaces: sphere, even asphere
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.65
- wavelength_um: 0.193
- reading: AI

## Description

A four times reducing lens for making chips, by Canon. Strong negative groups keep the image flat,
and 8 aspheric surfaces correct the rest, so 20 lenses are enough. All lenses are of quartz glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193 nm, the wavelength of the patent: SiO2 1.5602.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 64.4 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 21.483 | SiO2 |  |
| 2 | -223.52 | 0.7 | air | asphere |
| 3 | 324.053 | 19.299 | SiO2 |  |
| 4 | -353.7 | 42.878 | air |  |
| 5 | -194.376 | 11 | SiO2 |  |
| 6 | 169.712 | 9.737 | air |  |
| 7 | infinity | 11 | SiO2 |  |
| 8 | 176.122 | 49.836 | air | asphere |
| 9 | infinity | 22.771 | SiO2 |  |
| 10 | -185.168 | 0.7 | air | asphere |
| 11 | 423.634 | 23.637 | SiO2 |  |
| 12 | -244.092 | 34.286 | air |  |
| 13 | -219.694 | 11 | SiO2 |  |
| 14 | 180.011 | 35.532 | air |  |
| 15 | -101.095 | 11 | SiO2 | asphere |
| 16 | infinity | 36.544 | air |  |
| 17 | infinity | 41.224 | SiO2 |  |
| 18 | -165 | 0.7 | air | asphere |
| 19 | 613.013 | 37.099 | SiO2 |  |
| 20 | -314.522 | 0.7 | air |  |
| 21 | 155.889 | 46.421 | SiO2 |  |
| 22 | -16193.78 | 37.763 | air |  |
| 23 | -545.453 | 11 | SiO2 |  |
| 24 | 123.496 | 47.345 | air |  |
| 25 | -107.334 | 11 | SiO2 | asphere |
| 26 | infinity | 22.957 | air |  |
| 27 | infinity | 39.601 | SiO2 |  |
| 28 | -369.755 | 32.4 | air |  |
| 29 | infinity | 31.385 | SiO2 |  |
| 30 | -260.069 | 3.099 | air | asphere |
| 31 | 320.054 | 35.813 | SiO2 |  |
| 32 | -1109.205 | 0.7 | air |  |
| 33 | 180 | 44.852 | SiO2 |  |
| 34 | infinity | 0.7 | air |  |
| 35 | 118 | 45.269 | SiO2 |  |
| 36 | 243.132 | 13.16 | air |  |
| 37 | -1170.643 | 16.269 | SiO2 |  |
| 38 | 83.151 | 5.965 | air |  |
| 39 | 113.618 | 41.305 | SiO2 | asphere |
| 40 | infinity | 27.47 | air |  |

SiO2 is fused silica with the index 1.5602.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.46117E-08 | -1.254678E-12 | 1.741418E-17 | -3.942618E-21 | 2.970299E-27 |
| 8 | 0 | 1.330433E-08 | 3.996524E-12 | -6.42534E-16 | 8.539215E-20 | -1.018743E-23 |
| 10 | 0 | -7.314349E-08 | -3.668407E-13 | -6.55124E-17 | -5.632962E-21 | -1.001277E-24 |
| 15 | 0 | -8.288231E-08 | 4.47004E-12 | 9.953928E-16 | 1.175441E-19 | 4.548658E-25 |
| 18 | 0 | -3.010817E-09 | 7.230562E-13 | 1.976312E-17 | 3.752192E-22 | -2.789718E-26 |
| 25 | 0 | -2.381635E-08 | 5.863091E-13 | 1.88735E-17 | -6.092378E-21 | 2.398328E-24 |
| 30 | 0 | 1.189738E-09 | 2.57927E-13 | -9.540845E-19 | 1.898098E-22 | -4.477469E-27 |
| 39 | 0 | -5.338672E-08 | 2.479306E-11 | 2.425502E-15 | -1.556929E-19 | 7.470691E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.65 |  | 0.0065 | printed | text |
| image | paraxial image behind the last surface of the table |  | 27.47 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: two aspheric constants C are changed. For surface 8 the patent prints -6.425340E-15,
  and E-16 is used. For surface 15 it prints 7.953928E-16, and 9.953928E-16 is used. With the
  printed numbers the path difference on the axis is 5 waves. This pair fits best, but the trace
  alone does not prove it.
- The last thickness is not printed. It is the printed length of 1000 mm from mask to wafer minus
  all other distances.
- Aperture: the numerical aperture 0.65 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an exposure region of 27.3 mm diameter. This is half of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.02 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
