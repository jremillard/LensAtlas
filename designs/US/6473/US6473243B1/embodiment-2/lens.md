# Lithography lens with mirrors, 157 nm, NA 0.75, table 2

- lens: US6473243B1/embodiment-2
- source: US6473243B1
- example: Table 2, in text.md
- type: lithography, mirrors and lenses
- elements: 11
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.166667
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

- Object at a distance of 242.1618 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.125.
- Field: image heights up to 8.2.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 348.3645 | 20.352 | 1.5600000 |  |
| 2 | sphere | -3554.8348 | 467.3225 | air |  |
| 3 | even asphere | 239.8908 | 34.8496 | 1.5600000 |  |
| 4 | sphere | 1352.4428 | 15.8591 | air |  |
| 5 | sphere | 102.0339 | 25.6961 | 1.5600000 |  |
| 6 | even asphere | 135.8731 | 15 | air |  |
| 7 | sphere | infinity | 33.001 | air | stop |
| 8 | even asphere | -1646.0094 | 15 | 1.5600000 |  |
| 9 | sphere | 162.8326 | 12.659 | air |  |
| 10 | even asphere | 3782.8629 | 28.4575 | 1.5600000 |  |
| 11 | sphere | -167.47 | 138.8995 | air |  |
| 12 | sphere | -667.4486 | 23.132 | 1.5600000 |  |
| 13 | even asphere | -98.3804 | 12.2947 | air |  |
| 14 | sphere | 238.6417 | 40 | 1.5600000 |  |
| 15 | even asphere | 450.8009 | 367.0741 | air |  |
| 16 | even asphere | -1060.8317 | 35.7201 | 1.5600000 |  |
| 17 | sphere | -12438.4006 | -35.7201 | mirror |  |
| 18 | even asphere | -1060.8317 | -225.9787 | air |  |
| 19 | sphere | 345.5693 | 225.9787 | mirror |  |
| 20 | even asphere | -1060.8317 | 35.7201 | 1.5600000 |  |
| 21 | sphere | -12438.4006 | 10.3738 | air |  |
| 22 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.6 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.99908E-09 | -2.61608E-14 | 1.74287E-18 | -8.6706E-23 | 0 | 0 |
| 3 | 0 | -1.46594E-07 | -3.72404E-12 | 7.48186E-17 | 7.76854E-21 | -9.84338E-26 | 0 |
| 6 | 0 | -1.31223E-07 | 4.10629E-12 | 1.24814E-15 | -6.18827E-20 | -2.87148E-24 | 0 |
| 8 | 0 | -9.95674E-08 | -1.74464E-12 | 4.69373E-16 | -1.31864E-20 | -5.68871E-24 | 0 |
| 10 | 0 | 1.43307E-08 | -1.22504E-13 | -4.09091E-16 | -1.157E-20 | 0 | 0 |
| 13 | 0 | 1.8842E-07 | -6.07613E-12 | 2.32619E-15 | -2.0969E-19 | 2.06538E-23 | 0 |
| 15 | 0 | -1.45913E-07 | 2.29629E-11 | -4.70746E-15 | 3.43229E-19 | 0 | 0 |
| 16 | 18.25626 | 7.1092E-09 | -2.92379E-14 | -4.67533E-19 | 4.87403E-23 | -1.11194E-27 | 1.25627E-32 |
| 18 | 18.25626 | 7.1092E-09 | -2.92379E-14 | -4.67533E-19 | 4.87403E-23 | -1.11194E-27 | 1.25627E-32 |
| 20 | 18.25626 | 7.1092E-09 | -2.92379E-14 | -4.67533E-19 | 4.87403E-23 | -1.11194E-27 | 1.25627E-32 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.166667 |  | 0.000667 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.75. The one at the object is
  calculated with the magnification.
- Misprint: the name of the third surface that shares the aspheric terms of surface 16 is printed as
  10. 20 is used. US6639734B2, a second patent with the same tables, has 20. Surface 10 has its own
  terms.
- Field: the image field has a diameter of 16.4 mm.
- With this correction the path difference on the axis at NA 0.75 is 0.017 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
