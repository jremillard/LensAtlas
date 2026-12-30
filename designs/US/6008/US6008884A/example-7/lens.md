# US6008884A, example 7: lens for printing chips with ultraviolet light, NA 0.75

- lens: US6008884A/example-7
- source: US6008884A
- example: Working example 7, in text.md
- type: lithography, lenses
- elements: 28
- surfaces: sphere, even asphere
- materials: index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.75
- wavelength_um: 0.2484
- reading: AI

## Description

A lens for wafer exposure at 248.4 nm that reduces a mask 4 times. All 28 lenses are of fused silica
and 3 surfaces are aspheric. The numerical aperture on the wafer is 0.75.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 60 from surface 1.
- Stop: surface 39.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 14.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -394.79113 | 18 | 1.50839 |  |
| 2 | 316.86963 | 3.432096 | air |  |
| 3 | 385.17199 | 23.97142 | 1.50839 |  |
| 4 | -332.08412 | 0.5 | air |  |
| 5 | 385.76588 | 23.018363 | 1.50839 |  |
| 6 | -462.41329 | 0.5 | air |  |
| 7 | 261.83315 | 24.873425 | 1.50839 |  |
| 8 | -662.07882 | 0.5 | air |  |
| 9 | 217.44326 | 26.470552 | 1.50839 |  |
| 10 | 130.19538 | 18.160493 | air |  |
| 11 | 577.89686 | 13 | 1.50839 |  |
| 12 | 151.58758 | 21.170084 | air |  |
| 13 | -399.45469 | 13 | 1.50839 |  |
| 14 | 213.9737 | 23.645709 | air |  |
| 15 | -198.33421 | 13 | 1.50839 |  |
| 16 | 596.96132 | 28.357042 | air | asphere |
| 17 | -145.18221 | 13 | 1.50839 |  |
| 18 | -662.45369 | 12.854593 | air |  |
| 19 | -556.70481 | 27.433961 | 1.50839 |  |
| 20 | -204.71209 | 0.5 | air |  |
| 21 | -1365.1524 | 34.520424 | 1.50839 |  |
| 22 | -251.4553 | 0.5 | air |  |
| 23 | 16097.83839 | 39.574978 | 1.50839 |  |
| 24 | -310.66803 | 0.5 | air |  |
| 25 | 443.70292 | 39.230416 | 1.50839 |  |
| 26 | -946.94062 | 0.5 | air |  |
| 27 | 322.23157 | 38.264073 | 1.50839 |  |
| 28 | -5486.68682 | 0.5 | air |  |
| 29 | 217.2246 | 34.776707 | 1.50839 |  |
| 30 | 799.91884 | 18.173304 | air |  |
| 31 | 12387.52204 | 13 | 1.50839 |  |
| 32 | 125.69696 | 61.545246 | air |  |
| 33 | -192.59778 | 13.177083 | 1.50839 |  |
| 34 | 191.97054 | 68.673889 | air | asphere |
| 35 | -173.96143 | 23.724806 | 1.50839 |  |
| 36 | -1430.00455 | 12.091296 | air |  |
| 37 | -518.50264 | 25.875 | 1.50839 | asphere |
| 38 | -213.41585 | 0.500095 | air |  |
| 39 | infinity | 12.65 | air | stop |
| 40 | 1394.83283 | 38.762785 | 1.50839 |  |
| 41 | -348.55455 | 0.514756 | air |  |
| 42 | 589.68098 | 49.37387 | 1.50839 |  |
| 43 | -363.24607 | 18.952009 | air |  |
| 44 | -261.91151 | 21.961806 | 1.50839 |  |
| 45 | -400 | 0.5 | air |  |
| 46 | 380.51168 | 35 | 1.50839 |  |
| 47 | 2500 | 0.5 | air |  |
| 48 | 255.67104 | 35 | 1.50839 |  |
| 49 | 850.67403 | 0.5 | air |  |
| 50 | 175 | 33.349227 | 1.50839 |  |
| 51 | 354.54268 | 0.5 | air |  |
| 52 | 147.57414 | 30.804902 | 1.50839 |  |
| 53 | 309.21683 | 8.726274 | air |  |
| 54 | 550 | 13 | 1.50839 |  |
| 55 | 92.71485 | 21.778859 | air |  |
| 56 | 94.51983 | 75.002069 | 1.50839 |  |
| 57 | 660.56474 | 12.598236 | air |  |

Materials are the index alone. The patent does not name the glass; the index is that of fused
silica.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 16 | -0.080829 | 2.5783E-09 | -6.23179E-13 | -1.03089E-18 | 2.54598E-22 | 0 | 0 | 0 |
| 34 | -0.091698 | -1.62846E-08 | -9.80291E-13 | 2.03271E-17 | 1.78089E-21 | 0 | 0 | 0 |
| 37 | -6.872295 | 4.13563E-10 | 1.66773E-13 | 1.44211E-18 | 1.94986E-22 | -4.32989E-28 | 1.97137E-31 | -7.35338E-37 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.25 |  | 0.001 | printed | table |
| bf | distance from the last surface to the image |  | 12.598236 | mm | 0.05 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Length from object to image: printed 1200 mm, sum of the table 1199.990 mm.
- The patent prints the numerical aperture at the image, 0.75. The one at the object is this times
  the magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
