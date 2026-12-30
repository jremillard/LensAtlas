# Lithography lens with mirrors, 157 nm, NA 0.75, table 6

- lens: US6665126B2/embodiment-6
- source: US6665126B2
- example: Table 6, in text.md
- type: lithography, mirrors and lenses
- elements: 22
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.75
- wavelength_um: 0.15713
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 157 nm, by Zeiss, from the patent
"Projection exposure lens with aspheric elements". Flat mirrors fold the light to a concave mirror
and back.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 157.1 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 34 from surface 1.
- Stop: surface 37.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.7.
- Image: surface 50, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 340.25194 | 18 | 1.559710 |  |
| 2 | sphere | -23456.66512 | 91 | air |  |
| 3 | sphere | infinity | 427.039664 | air |  |
| 4 | sphere | infinity | 0 | air |  |
| 5 | sphere | 339.11803 | 22 | 1.559710 |  |
| 6 | sphere | 677.92271 | 23 | air |  |
| 7 | sphere | -270.98695 | 13 | 1.559710 |  |
| 8 | sphere | -16554.24766 | 44.216394 | air |  |
| 9 | sphere | -179.26036 | 14 | 1.559710 |  |
| 10 | sphere | -499.04921 | 16.743922 | air |  |
| 11 | sphere | infinity | 1e-05 | mirror | plane mirror |
| 12 | even asphere | 244.48659 | 16.743922 | mirror | mirror |
| 13 | sphere | 499.04921 | 14 | 1.559710 |  |
| 14 | sphere | 179.26036 | 44.216394 | air |  |
| 15 | sphere | 16554.24766 | 13 | 1.559710 |  |
| 16 | sphere | 270.98695 | 23 | air |  |
| 17 | sphere | -677.92271 | 22 | 1.559710 |  |
| 18 | sphere | -339.11803 | 0 | air |  |
| 19 | sphere | infinity | 424.039664 | air |  |
| 20 | sphere | infinity | 48.414185 | air |  |
| 21 | sphere | infinity | 60 | air |  |
| 22 | sphere | infinity | 0 | air |  |
| 23 | sphere | 709.73646 | 35 | 1.559710 |  |
| 24 | sphere | -405.7015 | 1 | air |  |
| 25 | sphere | 232.80755 | 20 | 1.559710 |  |
| 26 | sphere | 383.54136 | 54.440692 | air |  |
| 27 | sphere | -399.49382 | 20 | 1.559710 |  |
| 28 | sphere | -455.7682 | 1 | air |  |
| 29 | sphere | -581.98648 | 32 | 1.559710 |  |
| 30 | sphere | -449.85046 | 13.936275 | air |  |
| 31 | sphere | 834.67326 | 35.000041 | 1.559710 |  |
| 32 | even asphere | 504.57916 | 338.825443 | air |  |
| 33 | sphere | 295.96006 | 14.999813 | 1.559710 |  |
| 34 | sphere | 178.17958 | 32.488787 | air |  |
| 35 | sphere | 304.23731 | 32 | 1.559710 |  |
| 36 | sphere | -637.25902 | 81.513603 | air |  |
| 37 | sphere | infinity | -10.1611 | air | stop |
| 38 | sphere | 160.25766 | 19.621815 | 1.559710 |  |
| 39 | even asphere | 250.377 | 43.823508 | air |  |
| 40 | sphere | 369.18529 | 21 | 1.559710 |  |
| 41 | sphere | -739.90155 | 1 | air |  |
| 42 | sphere | 137.71809 | 39.719231 | 1.559710 |  |
| 43 | sphere | 762.01416 | 15.339626 | air |  |
| 44 | sphere | -233.76287 | 10 | 1.559710 |  |
| 45 | sphere | -1034.38004 | 1 | air |  |
| 46 | sphere | 151.43369 | 35.374148 | 1.559710 |  |
| 47 | sphere | -21273.43749 | 3.512053 | air |  |
| 48 | sphere | 127.02508 | 44.121911 | 1.559710 |  |
| 49 | even asphere | -4741.44116 | 12.070337 | air |  |
| 50 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.1 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 12 | 0 | -8.37113E-11 | -2.5111E-14 | -1.30822E-18 | -6.80466E-23 | -1.29779E-27 | -6.4605E-32 |
| 32 | 0 | 2.01937E-08 | 2.55796E-13 | -1.23108E-18 | 1.15629E-21 | -1.1044E-25 | 4.56621E-30 |
| 39 | 0 | 1.9234E-08 | -3.48224E-13 | -2.23569E-17 | -3.80011E-22 | 5.23462E-26 | 2.64881E-30 |
| 49 | 0 | 9.48304E-08 | -3.22641E-11 | -2.81077E-14 | 8.4401E-17 | -7.78064E-20 | 2.77302E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.2 |  | 0.0008 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.75. The one at the object is
  calculated with the magnification.
- Index: not printed. 1.559710 for calcium fluoride at 157.13 nm is used.
- Field: a slit of 22 x 7 mm, 4.62 mm off the axis at the image.
- Straight drawing: the folding mirrors stand at an angle in the patent. The table has them straight
  on one axis.
- With NA 0.75 the path difference on the axis is 0.035 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
