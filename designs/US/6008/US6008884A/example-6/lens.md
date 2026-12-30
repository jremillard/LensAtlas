# US6008884A, example 6: lens for printing chips with ultraviolet light, NA 0.75

- lens: US6008884A/example-6
- source: US6008884A
- example: Working example 6, in text.md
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
and 2 surfaces are aspheric. The numerical aperture on the wafer is 0.75.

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
| 1 | -420.30684 | 18 | 1.50839 |  |
| 2 | 304.38947 | 4.844904 | air |  |
| 3 | 409.93724 | 25 | 1.50839 |  |
| 4 | -345.79137 | 0.5 | air |  |
| 5 | 344.48673 | 24 | 1.50839 |  |
| 6 | -492.43913 | 0.5 | air |  |
| 7 | 268.47429 | 22 | 1.50839 |  |
| 8 | -561.19048 | 0.5 | air |  |
| 9 | 228.49034 | 29.172376 | 1.50839 |  |
| 10 | 124.66129 | 21.915174 | air |  |
| 11 | 2782.29168 | 13 | 1.50839 |  |
| 12 | 168.55342 | 21.234352 | air |  |
| 13 | -322.47044 | 13 | 1.50839 |  |
| 14 | 323.01386 | 22.100306 | air |  |
| 15 | -182.3932 | 13 | 1.50839 |  |
| 16 | 1378.53916 | 26.7438 | air |  |
| 17 | -144.71537 | 13 | 1.50839 |  |
| 18 | -834.60001 | 13.27996 | air |  |
| 19 | -543.8312 | 27.401869 | 1.50839 |  |
| 20 | -205.14464 | 0.5 | air |  |
| 21 | -800.01554 | 34.638631 | 1.50839 |  |
| 22 | -224.70509 | 0.5 | air |  |
| 23 | -25065.93947 | 39.466543 | 1.50839 |  |
| 24 | -301.52652 | 0.5 | air |  |
| 25 | 345.26248 | 39.230416 | 1.50839 |  |
| 26 | -2517.70773 | 0.5 | air |  |
| 27 | 314.768 | 38.166279 | 1.50839 |  |
| 28 | -17038.7503 | 0.5 | air |  |
| 29 | 200 | 34.537615 | 1.50839 |  |
| 30 | 557.24026 | 17.007263 | air |  |
| 31 | 2180.25083 | 13.025262 | 1.50839 |  |
| 32 | 123.59069 | 61.421633 | air |  |
| 33 | -205.9873 | 13.177083 | 1.50839 |  |
| 34 | 202.28713 | 68.57239 | air | asphere |
| 35 | -159.41306 | 24.495231 | 1.50839 |  |
| 36 | -3005.44394 | 14.667092 | air |  |
| 37 | -697.48612 | 25.875 | 1.50839 | asphere |
| 38 | -225.08993 | 0.5 | air |  |
| 39 | infinity | 12.65 | air | stop |
| 40 | 1639.18095 | 38.602593 | 1.50839 |  |
| 41 | -334.50135 | 0.5 | air |  |
| 42 | 578.12145 | 49.37387 | 1.50839 |  |
| 43 | -367.69622 | 15.341733 | air |  |
| 44 | -266.4572 | 21.961806 | 1.50839 |  |
| 45 | -400.63356 | 0.733794 | air |  |
| 46 | 387.43403 | 35 | 1.50839 |  |
| 47 | 2408.33297 | 0.5 | air |  |
| 48 | 250.43557 | 35 | 1.50839 |  |
| 49 | 806.4295 | 0.5 | air |  |
| 50 | 175 | 35.921145 | 1.50839 |  |
| 51 | 377.77144 | 1.715742 | air |  |
| 52 | 146.02491 | 30.182778 | 1.50839 |  |
| 53 | 302.71543 | 10.356697 | air |  |
| 54 | 550 | 13 | 1.50839 |  |
| 55 | 88.62882 | 21.641507 | air |  |
| 56 | 89.87518 | 67.897884 | 1.50839 |  |
| 57 | 610.57068 | 12.64727 | air |  |

Materials are the index alone. The patent does not name the glass; the index is that of fused
silica.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 34 | 0.022695 | -1.27712E-08 | -9.86372E-13 | 1.60059E-17 | 1.43506E-21 | 0 | 0 | 0 |
| 37 | -6.954337 | 1.7668E-10 | 5.44891E-14 | 1.10204E-18 | 1.58373E-22 | -2.49194E-27 | 1.6687E-31 | -2.94689E-37 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.25 |  | 0.001 | printed | table |
| bf | distance from the last surface to the image |  | 12.64727 | mm | 0.05 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Length from object to image: printed 1200 mm, sum of the table 1200.000 mm.
- The patent prints the numerical aperture at the image, 0.75. The one at the object is this times
  the magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
