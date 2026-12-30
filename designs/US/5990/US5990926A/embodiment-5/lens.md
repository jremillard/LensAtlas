# Lithography lens for 248 nm, NA 0.6, embodiment 5

- lens: US5990926A/embodiment-5
- source: US5990926A
- example: Table 5, in text.md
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
| 2 | 242.45543 | 11.901451 | air |  |
| 3 | 523.34812 | 25.803003 | 1.508379 |  |
| 4 | -260.42208 | 0.57165 | air |  |
| 5 | 751.47064 | 18.161301 | 1.508379 |  |
| 6 | -691.38443 | 0.567617 | air |  |
| 7 | 214.08891 | 33.402776 | 1.508379 |  |
| 8 | -294.00765 | 7.707797 | air |  |
| 9 | 225.55406 | 29.656696 | 1.508379 |  |
| 10 | 101.9873 | 20.846916 | air |  |
| 11 | -240.00452 | 12.5 | 1.508379 |  |
| 12 | 125.76214 | 23.095969 | air |  |
| 13 | -112.80432 | 12.5 | 1.508379 |  |
| 14 | 325.0093 | 56.353855 | air |  |
| 15 | infinity | 37.842296 | 1.508379 |  |
| 16 | -153.10472 | 0.534776 | air |  |
| 17 | 320.52016 | 34.344395 | 1.508379 |  |
| 18 | -449.19096 | 0.5 | air |  |
| 19 | 214.97055 | 27.921348 | 1.508379 |  |
| 20 | 1750.64986 | 0.5 | air |  |
| 21 | 127.11401 | 41.248269 | 1.508379 |  |
| 22 | 92.86094 | 33.145657 | air |  |
| 23 | -223.01006 | 12.5 | 1.508379 |  |
| 24 | 149.08126 | 26.927815 | air |  |
| 25 | -131.0159 | 17.77972 | 1.508379 | asphere |
| 26 | 949.33234 | 17.386703 | air |  |
| 27 | infinity | 26.291296 | 1.508379 |  |
| 28 | -212.8272 | 15.021418 | air |  |
| 29 | infinity | 54.155436 | air | stop |
| 30 | 1183.61305 | 35.578138 | 1.508379 |  |
| 31 | -250.7679 | 0.585444 | air |  |
| 32 | 286.36467 | 37.260794 | 1.508379 |  |
| 33 | -746.99677 | 0.50261 | air |  |
| 34 | 134.09081 | 43.525058 | 1.508379 |  |
| 35 | 636.06254 | 12.0861 | air | asphere |
| 36 | -804.77784 | 26.858931 | 1.508379 |  |
| 37 | 1458.66326 | 54.507205 | air |  |
| 38 | 79.04295 | 36.170213 | 1.508379 |  |
| 39 | 173.82937 | 4.789257 | air |  |
| 40 | -704.11819 | 21.467883 | 1.508379 |  |
| 41 | infinity | 15 | air |  |

The number in the material column is the index at 248.4 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 25 | 0.1265 | 0 | 6.53855E-13 | -4.25098E-18 | -7.60847E-21 |
| 35 | 8.855726 | 0 | -7.00941E-13 | -1.28246E-17 | -1.19516E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.6. The one at the object is
  calculated with the magnification.
- Misprint: the radius of surface 33 is printed as -749.99677. -746.99677 is used. Only so do the
  rays meet in one point.
- Field: the image field has a diameter of 26.45 mm.
- With this correction the path difference on the axis at NA 0.6 is 0.016 of a wavelength, so the
  rest of the table is right.
- Misprint: the radius of surface 23 is printed as -223/01006. -223.01006 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
