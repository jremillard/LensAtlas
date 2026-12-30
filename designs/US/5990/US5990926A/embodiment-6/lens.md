# Lithography lens for 248 nm, NA 0.6, embodiment 6

- lens: US5990926A/embodiment-6
- source: US5990926A
- example: Table 6, in text.md
- type: lithography, lenses
- elements: 20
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
- Stop: surface 29.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 12.5 | 1.508379 |  |
| 2 | 255.47664 | 13.744932 | air |  |
| 3 | 579.54107 | 24.120539 | 1.508379 |  |
| 4 | -296.97293 | 0.5 | air |  |
| 5 | 360.30213 | 23.921751 | 1.508379 |  |
| 6 | -518.0132 | 0.5 | air |  |
| 7 | 235.20616 | 30.575786 | 1.508379 |  |
| 8 | -337.0212 | 0.528888 | air |  |
| 9 | 196.1524 | 26.07186 | 1.508379 |  |
| 10 | 96.11026 | 23.742112 | air |  |
| 11 | -211.74969 | 12.5 | 1.508379 |  |
| 12 | 116.25733 | 24.318888 | air |  |
| 13 | -117.53209 | 12.5 | 1.508379 |  |
| 14 | 358.01887 | 50.364862 | air |  |
| 15 | infinity | 35.833599 | 1.508379 |  |
| 16 | -159.69404 | 0.5 | air |  |
| 17 | 283.91436 | 37.327486 | 1.508379 |  |
| 18 | -420.55889 | 0.5 | air |  |
| 19 | 285.13866 | 29.027762 | 1.508379 |  |
| 20 | -1063.25179 | 0.5 | air |  |
| 21 | 144.16855 | 41.101311 | 1.508379 |  |
| 22 | 103.83866 | 37.28366 | air |  |
| 23 | -179.98749 | 12.5 | 1.508379 |  |
| 24 | 200.31244 | 28.121268 | air |  |
| 25 | -134.92586 | 16.515898 | 1.508379 |  |
| 26 | infinity | 19.038971 | air |  |
| 27 | -165.44424 | 27.812632 | 1.508379 |  |
| 28 | -131.30012 | 15 | air |  |
| 29 | infinity | 53.792433 | air | stop |
| 30 | 500.80585 | 38.09854 | 1.508379 | asphere |
| 31 | -273.9814 | 0.5 | air |  |
| 32 | 190.01133 | 44.447155 | 1.508379 |  |
| 33 | infinity | 9.384077 | air |  |
| 34 | 144.32353 | 39.178462 | 1.508379 |  |
| 35 | 464.62668 | 13.230201 | air |  |
| 36 | infinity | 19.014945 | 1.508379 |  |
| 37 | 776.69431 | 55.495151 | air |  |
| 38 | 74.82933 | 34.114139 | 1.508379 |  |
| 39 | 162.0608 | 4.889893 | air |  |
| 40 | -442.98277 | 15.903481 | 1.508379 |  |
| 41 | infinity | 15 | air |  |

The number in the material column is the index at 248.4 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 30 | 0 | -1.81127E-08 | 1.08199E-13 | -2.98983E-18 | -1.7414E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.6. The one at the object is
  calculated with the magnification.
- Field: the image field has a diameter of 26.45 mm.
- With NA 0.6 the path difference on the axis is 0.025 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
