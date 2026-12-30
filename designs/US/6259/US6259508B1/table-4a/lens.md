# Lithography lens for 248 nm, NA 0.8, working example 4

- lens: US6259508B1/table-4a
- source: US6259508B1
- example: Tables 4A and 4B, in text.md
- type: lithography, lenses
- elements: 28
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.8
- wavelength_um: 0.2484
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 248 nm, by Nikon, from
the patent "Projection optical system and exposure apparatus and method". A high numerical aperture
with a few aspheric surfaces. All lenses are of quartz.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 56.195 from surface 1.
- Stop: surface 42.
- Numerical aperture at the object 0.2.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -281.019 | 13 | 1.50839 |  |
| 2 | 316.929 | 8.609 | air |  |
| 3 | 2500 | 26.225 | 1.50839 |  |
| 4 | -303.36 | 1 | air |  |
| 5 | 804.062 | 24.227 | 1.50839 |  |
| 6 | -318.842 | 1 | air |  |
| 7 | 354.459 | 29.152 | 1.50839 |  |
| 8 | -377.293 | 1 | air |  |
| 9 | 263.543 | 17 | 1.50839 |  |
| 10 | 199.659 | 6.604 | air |  |
| 11 | 295.344 | 30.241 | 1.50839 |  |
| 12 | -307.153 | 1.074 | air |  |
| 13 | -2000 | 13.052 | 1.50839 |  |
| 14 | 152.095 | 25.535 | air |  |
| 15 | -226.948 | 12 | 1.50839 |  |
| 16 | 199.97 | 23.919 | air |  |
| 17 | -200.43 | 12.5 | 1.50839 |  |
| 18 | 750 | 29.58 | air |  |
| 19 | -134.929 | 18 | 1.50839 |  |
| 20 | -423.324 | 6.957 | air |  |
| 21 | -286.676 | 29.399 | 1.50839 |  |
| 22 | -167.682 | 1 | air |  |
| 23 | infinity | 40.813 | 1.50839 |  |
| 24 | -266.938 | 1 | air |  |
| 25 | 3220.051 | 42.89 | 1.50839 |  |
| 26 | -317.569 | 1 | air |  |
| 27 | 302.026 | 48.17 | 1.50839 |  |
| 28 | -1518.815 | 1 | air | asphere |
| 29 | 171.737 | 46.214 | 1.50839 |  |
| 30 | 481.358 | 20.022 | air |  |
| 31 | 458.364 | 20.729 | 1.50839 |  |
| 32 | 121.84 | 46.884 | air |  |
| 33 | -203.076 | 12 | 1.50839 | asphere |
| 34 | 185 | 45.147 | air |  |
| 35 | -121.196 | 12.85 | 1.50839 |  |
| 36 | infinity | 11.728 | air |  |
| 37 | -465.519 | 39.959 | 1.50839 | asphere |
| 38 | -170.031 | 4.118 | air |  |
| 39 | infinity | 8.882 | air |  |
| 40 | 663.26 | 40.673 | 1.50839 |  |
| 41 | -392.224 | 0 | air |  |
| 42 | infinity | 9.244 | air | stop |
| 43 | 1492.727 | 49.719 | 1.50839 |  |
| 44 | -277.593 | 12.757 | air |  |
| 45 | -214.522 | 27.25 | 1.50839 |  |
| 46 | -282.481 | 10 | air |  |
| 47 | 261.717 | 41.243 | 1.50839 |  |
| 48 | 1246.12 | 1 | air |  |
| 49 | 188 | 39.612 | 1.50839 |  |
| 50 | 439.103 | 1 | air |  |
| 51 | 178 | 29.125 | 1.50839 |  |
| 52 | 307.599 | 1 | air |  |
| 53 | 147.699 | 33.313 | 1.50839 |  |
| 54 | 461.089 | 4.088 | air | asphere |
| 55 | 612.505 | 24.5 | 1.50839 |  |
| 56 | 65.463 | 6.105 | air |  |
| 57 | 66 | 60 | 1.50839 |  |
| 58 | 373.143 | 8.547 | air |  |

The number in the material column is the index at 248.4 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 28 | 0 | -1.297E-09 | -2.23515E-14 | 2.71217E-19 | 4.78605E-24 | 0 | 0 |
| 33 | 1.140743 | -1.17013E-08 | 2.95847E-12 | 7.22796E-17 | 3.50053E-21 | -4.73158E-25 | 1.77468E-29 |
| 37 | -0.511241 | -2.90908E-09 | -3.82923E-13 | 9.51818E-19 | -1.02058E-21 | 7.38868E-26 | -3.11809E-30 |
| 54 | 0 | 6.88715E-09 | 8.36584E-13 | -4.26325E-17 | 9.02955E-22 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.8. The one at the object is
  calculated with the magnification.
- Field: 26.4 mm is the diameter on the wafer. The height is half of it.
- With NA 0.8 the path difference on the axis is 0.032 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
