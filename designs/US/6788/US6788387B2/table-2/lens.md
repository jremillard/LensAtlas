# Lithography lens for 193 nm, NA 0.8, table 2

- lens: US6788387B2/table-2
- source: US6788387B2
- example: Table 2, in text.md
- type: lithography, lenses
- elements: 51
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.8
- wavelength_um: 0.193304
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by Zeiss, from the patent
"Lithographic objective having a first lens group including only lenses having a positive refractive
power".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 193.3 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 32.75 from surface 1, in a medium 0.99998200.
- Stop: surface 36.
- Numerical aperture at the object 0.2.
- Field: image heights up to 13.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 469.70813 | 14.548 | 1.560289 | asphere |
| 2 | -20081.10295 | 5.1612 | 0.999712 |  |
| 3 | 354.86345 | 18.8041 | 1.560289 |  |
| 4 | -334.1575 | 9.4004 | 0.999712 |  |
| 5 | 381.44025 | 28.0599 | 1.560289 | asphere |
| 6 | 140.16853 | 27.1615 | 0.999712 |  |
| 7 | -149.8959 | 23.2652 | 1.560289 |  |
| 8 | 229.41466 | 33.1065 | 0.999712 |  |
| 9 | -105.40274 | 7 | 1.560289 |  |
| 10 | -336.5562 | 16.9549 | 0.999712 |  |
| 11 | -165.03805 | 10.7419 | 1.560289 |  |
| 12 | -147.21753 | 0.7575 | 0.999712 |  |
| 13 | -314.39712 | 27.771 | 1.560289 |  |
| 14 | -145.41305 | 0.75 | 0.999712 |  |
| 15 | -50326.68803 | 38.7705 | 1.560289 |  |
| 16 | -211.33124 | 0.75 | 0.999712 |  |
| 17 | 184.32395 | 41.8364 | 1.560289 |  |
| 18 | 1282.45923 | 0.75 | 0.999712 |  |
| 19 | 153.97703 | 35.815 | 1.560289 |  |
| 20 | 538.04124 | 8.4636 | 0.999712 | asphere |
| 21 | 180.72102 | 7.8641 | 1.560289 |  |
| 22 | 116.9483 | 38.5761 | 0.999712 |  |
| 23 | -292.06054 | 7 | 1.560289 |  |
| 24 | 121.89815 | 26.8278 | 0.999712 |  |
| 25 | -416.86096 | 7 | 1.560289 |  |
| 26 | 320.06306 | 34.0097 | 0.999712 |  |
| 27 | -106.74033 | 7.1599 | 1.560289 |  |
| 28 | 842.66128 | 12.413 | 0.999712 |  |
| 29 | -531.44217 | 35.227 | 1.560289 |  |
| 30 | -173.85357 | 0.75 | 0.999712 |  |
| 31 | 5293.05144 | 34.6817 | 1.560289 |  |
| 32 | -359.30358 | 5.8421 | 0.999712 |  |
| 33 | 1423.10335 | 73.8658 | 1.560289 |  |
| 34 | -302.64507 | 11.7059 | 0.999712 |  |
| 35 | infinity | -4.1059 | 0.999712 |  |
| 36 | 644.68375 | 29.3314 | 1.560289 | stop |
| 37 | -1224.04524 | 0.75 | 0.999712 |  |
| 38 | 324.02485 | 28.795 | 1.560289 |  |
| 39 | 1275.35626 | 44.6599 | 0.999712 |  |
| 40 | -246.29714 | 25.7695 | 1.560289 |  |
| 41 | -260.21284 | 0.75 | 0.999712 |  |
| 42 | 265.62632 | 25.9894 | 1.560289 |  |
| 43 | 689.74229 | 1.8638 | 0.999712 |  |
| 44 | 148.08236 | 25.7315 | 1.560289 |  |
| 45 | 256.3265 | 14.8743 | 0.999712 |  |
| 46 | 130.15491 | 28.8792 | 1.560289 |  |
| 47 | 554.81058 | 6.6463 | 0.999712 |  |
| 48 | infinity | 67.6214 | 1.501436 |  |
| 49 | infinity | 0.9 | 0.999712 |  |
| 50 | infinity | 4 | 1.560289 |  |
| 51 | infinity | 12.0035 | 0.99998200 |  |

The number in the material column is the index at 193.3 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 9.8184588E-08 | -3.4154428E-12 | 1.5764865E-16 | 2.223252E-20 | -7.9813714E-24 | 7.1685766E-28 |
| 5 | 0 | 2.6561042E-08 | 7.8262804E-13 | -2.4383904E-16 | -2.4860738E-20 | 8.20928858E-24 | -8.5904366E-28 |
| 20 | 0 | 2.0181058E-08 | -7.3832637E-13 | 3.2441071E-18 | -1.0806428E-22 | -4.8624119E-26 | 1.071849E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.8. The one at the object is
  calculated with the magnification.
- Misprint: the exponent of the term C6 of the lens L210 is printed as 0.10718490*10^-2.
  0.10718490*10^-30 is used. Only so do the rays meet in one point.
- Field: a slit of 8 x 26 mm at the image.
- Stop: the printed diaphragm lies at the front of this lens.
- Gas: the table gives the gas between the lenses with its own index, a little below 1.
- With this correction the path difference on the axis at NA 0.8 is 0.011 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Misprint corrected: A14 of surface 20 is printed as 1.071849E-31. With E-30 the blur (rms, at the
  best common focus) at field 0, 0.5, 0.8 and 1 is 0.07, 0.15, 0.12 and 0.09 um; as printed it is
  0.15, 1.3, 5.7 and 13.8 um.
