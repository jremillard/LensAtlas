# Lithography lens with a concave mirror, 193 nm, NA 1.1, table 1

- lens: US6995930B2/table-1
- source: US6995930B2
- example: Tables 1 and 2, in text.md
- type: lithography, mirrors and lenses
- elements: 23
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 1.1
- wavelength_um: 0.1933
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by Carl Zeiss, from the patent
"Catadioptric projection objective with geometric beam splitting". Water fills the space between the
last lens and the wafer. All lenses are of quartz.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 193.3 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 40.576559 from surface 1.
- Stop: surface 39.
- Numerical aperture at the object 0.275.
- Field: image heights up to 13.29.
- Image: surface 52, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | sphere | infinity | 10 | 1.56018811 |  |
| 3 | sphere | infinity | 1 | air |  |
| 4 | sphere | 319.475286 | 20.000234 | 1.56018811 |  |
| 5 | even asphere | 995.269474 | 68.424969 | air |  |
| 6 | sphere | infinity | 169.872505 | air |  |
| 7 | sphere | -970.753457 | 44.999585 | 1.56018811 |  |
| 8 | even asphere | -327.540786 | 217.911147 | air |  |
| 9 | sphere | -231.387741 | 17.5 | 1.56018811 |  |
| 10 | even asphere | -1065.06289 | 48.294619 | air |  |
| 11 | sphere | -196.821494 | 17.5 | 1.56018811 |  |
| 12 | even asphere | -525.772724 | 32.979078 | air |  |
| 13 | sphere | infinity | 0 | air |  |
| 14 | sphere | -264.796887 | -32.979078 | mirror | concave mirror |
| 15 | even asphere | -525.772724 | -17.5 | 1.56018811 |  |
| 16 | sphere | -196.821494 | -48.294619 | air |  |
| 17 | even asphere | -1065.06289 | -17.5 | 1.56018811 |  |
| 18 | sphere | -231.387741 | -217.911147 | air |  |
| 19 | even asphere | -327.540786 | -44.999585 | 1.56018811 |  |
| 20 | sphere | -970.753457 | -181.477269 | air |  |
| 21 | sphere | infinity | -128.395393 | air |  |
| 22 | sphere | infinity | -24.998738 | air |  |
| 23 | sphere | -312.774233 | -50.00013 | 1.56018811 |  |
| 24 | sphere | 938.03968 | -2.332118 | air |  |
| 25 | sphere | -715.324368 | -28.435222 | 1.56018811 |  |
| 26 | sphere | 1554.047709 | -0.949762 | air |  |
| 27 | even asphere | -626.921957 | -28.002516 | 1.56018811 |  |
| 28 | sphere | 1428.035483 | -37.991193 | air |  |
| 29 | sphere | 309.1562 | -9.521188 | 1.56018811 |  |
| 30 | sphere | 562.362375 | -181.567266 | air |  |
| 31 | sphere | 173.995248 | -9.499422 | 1.56018811 |  |
| 32 | sphere | -247.888809 | -29.437283 | air |  |
| 33 | even asphere | -8340.117725 | -32.129675 | 1.56018811 |  |
| 34 | sphere | 312.940978 | -7.46454 | air |  |
| 35 | even asphere | -929.377252 | -44.625129 | 1.56018811 |  |
| 36 | sphere | 333.512913 | -0.949477 | air |  |
| 37 | even asphere | -591.097249 | -44.418308 | 1.56018811 |  |
| 38 | sphere | 1614.017804 | -24.278142 | air |  |
| 39 | sphere | infinity | 23.329538 | air | stop |
| 40 | sphere | -302.573027 | -9.498538 | 1.56018811 |  |
| 41 | sphere | -225.452829 | -23.324104 | air |  |
| 42 | sphere | -374.450165 | -43.305784 | 1.56018811 |  |
| 43 | sphere | 1347.892608 | -0.947859 | air |  |
| 44 | sphere | -302.595256 | -44.140336 | 1.56018811 |  |
| 45 | sphere | 12394.382724 | -0.947473 | air |  |
| 46 | sphere | -220.761542 | -40.029388 | 1.56018811 |  |
| 47 | even asphere | -809.070272 | -0.946947 | air |  |
| 48 | sphere | -163.063737 | -40.300977 | 1.56018811 |  |
| 49 | sphere | -762.111474 | -0.946425 | air |  |
| 50 | sphere | -139.902742 | -77.435206 | 1.56018811 |  |
| 51 | sphere | infinity | -2 | 1.43667693 | water |
| 52 | sphere | infinity |  |  | image |

The number in the material column is the index at 193.3 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 5 | 0 | -1.188191E-08 | 1.967391E-13 | -7.746732E-18 | 4.382264E-23 | 4.532193E-26 | -3.233502E-30 |
| 8 | 0 | 3.591288E-09 | -3.350971E-14 | 1.502596E-18 | 2.954168E-23 | -6.493001E-28 | 3.320789E-32 |
| 10 | 0 | -4.79118E-09 | 6.912483E-14 | 2.275816E-19 | 1.312434E-22 | -4.7489E-27 | 1.399914E-31 |
| 12 | 0 | -8.429951E-10 | -5.232984E-15 | -3.132061E-19 | -2.344674E-23 | 6.334947E-28 | -1.231728E-32 |
| 15 | 0 | -8.429951E-10 | -5.232984E-15 | -3.132061E-19 | -2.344674E-23 | 6.334947E-28 | -1.231728E-32 |
| 17 | 0 | -4.79118E-09 | 6.912483E-14 | 2.275816E-19 | 1.312434E-22 | -4.7489E-27 | 1.399914E-31 |
| 19 | 0 | 3.591288E-09 | -3.350971E-14 | 1.502596E-18 | 2.954168E-23 | -6.493001E-28 | 3.320789E-32 |
| 27 | 0 | 5.683539E-09 | -6.541643E-15 | 2.750649E-19 | -5.788139E-23 | 2.220373E-27 | -8.916186E-32 |
| 33 | 0 | 8.560622E-09 | 1.349963E-12 | -1.587936E-16 | 8.00824E-21 | -2.874374E-25 | 6.21892E-30 |
| 35 | 0 | 2.328354E-08 | -2.144034E-12 | 1.398657E-16 | -5.252748E-21 | 1.188241E-25 | -1.696094E-30 |
| 37 | 0 | -1.335791E-09 | 8.056724E-13 | -4.148247E-17 | 9.137514E-22 | -1.616592E-26 | 2.274089E-31 |
| 47 | 0 | 1.418195E-08 | -1.409773E-12 | 6.196993E-17 | -1.830118E-21 | 3.946542E-26 | -2.728014E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 1.1. The one at the object is
  calculated with the magnification.
- Misprint: table 2 prints the heading "12 = 14" for a pair of aspheric surfaces. Surface 14 is the
  concave mirror. Surface 15 is the same lens surface on the way back and has the radius of surface
  12, so the terms belong to 12 and 15.
- Object distance: not printed. 40.5766 is calculated from the printed image distance. The
  magnification is then 0.25000, as printed.
- Straight drawing: the patent folds the light with plane mirrors. The table is drawn straight, so
  they are plane mirror rows without the angle.
- Field: 26 mm x 5.5 mm on the wafer. Half the diagonal is 13.29 mm.
- Stop: the text puts it at the thin lens with negative power behind the mirrors. Surface 39 is the
  plane without glass there.
- With this correction the path difference on the axis at NA 1.1 is 0.013 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
