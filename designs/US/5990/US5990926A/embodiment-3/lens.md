# Lithography lens for 248 nm, NA 0.6, embodiment 3

- lens: US5990926A/embodiment-3
- source: US5990926A
- example: Table 3, in text.md
- type: lithography, lenses
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.2484
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 248 nm, by Nikon, from
the patent "Projection lens systems for excimer laser exposure lithography". All lenses are quartz
glass, a few surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 100 from surface 1.
- Stop: surface 27.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2265.27179 | 21.640451 | 1.508379 |  |
| 2 | -339.80466 | 0.5 | air |  |
| 3 | 482.60945 | 19.815943 | 1.508379 |  |
| 4 | -513.43237 | 0.5 | air |  |
| 5 | 297.28511 | 22.277346 | 1.508379 |  |
| 6 | -500.64842 | 0.50723 | air |  |
| 7 | 244.67756 | 39.706568 | 1.508379 |  |
| 8 | 90.13996 | 20.734206 | air |  |
| 9 | -198.94142 | 12.5 | 1.508379 |  |
| 10 | 116.94032 | 22.785188 | air |  |
| 11 | -104.1536 | 12.5 | 1.508379 |  |
| 12 | 558.88708 | 43.481726 | air |  |
| 13 | -1360.69681 | 35.127935 | 1.508379 |  |
| 14 | -144.23023 | 0.592023 | air | asphere |
| 15 | 1469.14372 | 34.145254 | 1.508379 |  |
| 16 | -224.07257 | 0.5 | air |  |
| 17 | 236.25249 | 38.140534 | 1.508379 |  |
| 18 | -528.60765 | 0.5 | air |  |
| 19 | 129.22733 | 41.310932 | 1.508379 |  |
| 20 | 113.82504 | 20.736917 | air |  |
| 21 | infinity | 12.5 | 1.508379 |  |
| 22 | 138.86663 | 25.753978 | air |  |
| 23 | -149.32527 | 12.5 | 1.508379 | asphere |
| 24 | 196.66021 | 26.226328 | air |  |
| 25 | -122.32449 | 45 | 1.508379 |  |
| 26 | -120.23892 | 25.666094 | air |  |
| 27 | infinity | 15.00171 | air | stop |
| 28 | 264.48744 | 40.776135 | 1.508379 | asphere |
| 29 | -287.14987 | 37.805393 | air |  |
| 30 | 226.79195 | 30.868306 | 1.508379 |  |
| 31 | infinity | 0.505442 | air |  |
| 32 | 191.67845 | 31.132091 | 1.508379 | asphere |
| 33 | 1624.73913 | 9.938007 | air |  |
| 34 | -501.74689 | 12.5 | 1.508379 |  |
| 35 | infinity | 58.345592 | air |  |
| 36 | 68.20216 | 45 | 1.508379 |  |
| 37 | 136.88589 | 30.4 | air | asphere |

The number in the material column is the index at 248.4 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -0.155228 | 0 | -2.04903E-13 | -7.41494E-18 | -4.48612E-22 |
| 23 | 1.226042 | 0 | 2.96594E-12 | 7.59924E-16 | 1.83884E-20 |
| 28 | -4.147803 | 0 | 3.6683E-14 | 6.7217E-18 | -1.47266E-22 |
| 32 | 1.242956 | 0 | -4.14278E-13 | -1.9405E-17 | -1.16377E-21 |
| 37 | 6.463783 | 0 | -4.00826E-11 | -1.62903E-14 | -7.6143E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.6. The one at the object is
  calculated with the magnification.
- Misprint: the radius of surface 37 is printed as 13688589. 136.88589 is used. The decimal point is
  lost.
- Field: the image field has a diameter of 26.45 mm.
- With this correction the path difference on the axis at NA 0.6 is 0.012 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
