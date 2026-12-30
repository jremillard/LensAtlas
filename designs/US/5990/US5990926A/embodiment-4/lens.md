# Lithography lens for 248 nm, NA 0.6, embodiment 4

- lens: US5990926A/embodiment-4
- source: US5990926A
- example: Table 4, in text.md
- type: lithography, lenses
- elements: 17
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
| 1 | infinity | 31.064832 | 1.508379 |  |
| 2 | -319.19804 | 0.5 | air |  |
| 3 | 372.77743 | 21.522479 | 1.508379 |  |
| 4 | -527.12987 | 0.533269 | air |  |
| 5 | 257.97242 | 25.026431 | 1.508379 |  |
| 6 | -458.07687 | 0.5 | air |  |
| 7 | 192.89255 | 29.600874 | 1.508379 |  |
| 8 | 94.04524 | 20.189604 | air |  |
| 9 | -203.47606 | 12.5 | 1.508379 |  |
| 10 | 101.26386 | 25.350411 | air |  |
| 11 | -88.69592 | 12.5 | 1.508379 |  |
| 12 | 477.36249 | 38.837673 | air |  |
| 13 | -388.59866 | 29.772526 | 1.508379 |  |
| 14 | -128.56968 | 0.5 | air |  |
| 15 | infinity | 34.828818 | 1.508379 |  |
| 16 | -169.79089 | 0.5 | air |  |
| 17 | 164.20812 | 37.451141 | 1.508379 | asphere |
| 18 | -580.70477 | 0.534351 | air |  |
| 19 | 154.44848 | 43.662169 | 1.508379 |  |
| 20 | 65.57053 | 38.696552 | air | asphere |
| 21 | -202.76784 | 12.5 | 1.508379 |  |
| 22 | 177.36456 | 29.169335 | air |  |
| 23 | -113.08003 | 44.958063 | 1.508379 | asphere |
| 24 | -174.96085 | 1.384213 | air |  |
| 25 | infinity | 31.688913 | 1.508379 |  |
| 26 | -190.86857 | 15.033183 | air |  |
| 27 | infinity | 17.88836 | air | stop |
| 28 | 323.24389 | 42.918832 | 1.508379 |  |
| 29 | -944.48687 | 62.962549 | air |  |
| 30 | 198.47214 | 29.62382 | 1.508379 |  |
| 31 | 1011.70055 | 1.355644 | air |  |
| 32 | 176.37025 | 31.055074 | 1.508379 | asphere |
| 33 | 581.83982 | 42.219436 | air |  |
| 34 | 85.86514 | 44.511162 | 1.508379 |  |
| 35 | 177.65131 | 45.659429 | air | asphere |

The number in the material column is the index at 248.4 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | -2.661869 | 0 | -2.55048E-12 | 1.47406E-16 | -1.18805E-21 |
| 20 | -0.54908 | 0 | -1.15666E-11 | -1.24625E-15 | -3.55418E-20 |
| 23 | -0.224114 | 0 | -1.00718E-12 | -5.71948E-17 | -7.99517E-21 |
| 32 | -0.265654 | 0 | 2.33923E-13 | -8.2188E-18 | -7.83936E-22 |
| 35 | 5.748911 | 0 | -9.64512E-12 | -1.44424E-17 | -8.30129E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: the light on the axis is sharp, but the blur at the edge of the field is about 60 um.
  A term with a high power on a surface far from the stop is probably misprinted, or the stop is
  somewhere else. No single misprint was found that explains it.
- Aperture: the patent gives the numerical aperture at the image, 0.6. The one at the object is
  calculated with the magnification.
- Misprint: the name of the term A_3 of surface 20 is printed as A_2 a second time. A_3 is used.
- Misprint: the term A_3 of surface 35 is printed as -.144424 x 10^-14. -.144424 x 10^-16 is used.
  Only so do the rays meet in one point.
- Field: the image field has a diameter of 26.45 mm.
- With this correction the path difference on the axis at NA 0.6 is 0.036 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
