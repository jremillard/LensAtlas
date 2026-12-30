# Lithography lens for 157 nm with four mirrors, 5 times smaller, NA 0.8

- lens: US7030965B2/table-2
- source: US7030965B2
- example: Second embodiment, Table (2), FIG. 6, in text.md
- type: lithography, mirrors and lenses
- elements: 20
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: -0.2
- numerical_aperture: 0.8
- wavelength_um: 0.1576
- reading: AI

## Description

A lens with mirrors for making chips, by Nikon, for the light of the fluorine laser. Two parts with
two concave mirrors each keep the colors together, and a third part of lenses makes the small image.
All 16 lenses are of calcium fluoride and stand on one straight axis; 12 surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157.6 nm, the wavelength of the patent: CaF2 1.56.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 89.097796 from surface 1.
- Stop: surface 31.
- Numerical aperture at the object 0.16.
- Field: image heights up to 21.
- Image: surface 42, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -183.1465 | 19.722044 | CaF2 |  |
| 2 | even asphere | -172.17054 | 34.263431 | air |  |
| 3 | sphere | -461.61726 | 32.462803 | CaF2 |  |
| 4 | even asphere | -180.99449 | 199.550635 | air |  |
| 5 | sphere | -272.56734 | 13.359375 | CaF2 |  |
| 6 | sphere | -988.74052 | 13.790803 | air |  |
| 7 | sphere | -326.92312 | -13.790803 | mirror | concave mirror |
| 8 | sphere | -988.74052 | -13.359375 | CaF2 |  |
| 9 | sphere | -272.56734 | -179.450635 | air |  |
| 10 | sphere | 1164.40577 | 226.600813 | mirror | concave mirror |
| 11 | even asphere | -673.49253 | 52.893617 | CaF2 |  |
| 12 | sphere | -170.57409 | 1 | air |  |
| 13 | even asphere | 145.84783 | 18.775044 | CaF2 |  |
| 14 | sphere | 177.50368 | 1 | air |  |
| 15 | sphere | 174.53532 | 35.709621 | CaF2 |  |
| 16 | even asphere | 297.00962 | 294.044471 | air |  |
| 17 | sphere | -2044.05791 | -247.356971 | mirror | concave mirror |
| 18 | sphere | 160.43373 | -10.6875 | CaF2 |  |
| 19 | sphere | 366.71769 | -12 | air |  |
| 20 | sphere | 264.23742 | 12 | mirror | concave mirror |
| 21 | sphere | 366.71769 | 10.6875 | CaF2 |  |
| 22 | sphere | 160.43373 | 267.356971 | air |  |
| 23 | even asphere | 385.86277 | 39.609336 | CaF2 |  |
| 24 | sphere | -192.31716 | 45.851242 | air |  |
| 25 | sphere | -210.15146 | 15 | CaF2 |  |
| 26 | even asphere | -216.35913 | 193.996639 | air |  |
| 27 | even asphere | 224.33623 | 28.450755 | CaF2 |  |
| 28 | sphere | 112.85221 | 2.259549 | air |  |
| 29 | sphere | 118.06671 | 31.990438 | CaF2 |  |
| 30 | even asphere | -575.87913 | 51.431023 | air |  |
| 31 | sphere | infinity | 32.226964 | air | diaphragm |
| 32 | even asphere | 739.93426 | 27.150099 | CaF2 |  |
| 33 | sphere | -203.64309 | 1 | air |  |
| 34 | sphere | 180.06059 | 22.479157 | CaF2 |  |
| 35 | sphere | 737.32257 | 1 | air |  |
| 36 | sphere | 135.4846 | 23.362271 | CaF2 |  |
| 37 | even asphere | 559.50671 | 4.229139 | air |  |
| 38 | sphere | 120.7016 | 24.487231 | CaF2 |  |
| 39 | sphere | 372.54409 | 8.973147 | air |  |
| 40 | sphere | 91.59293 | 44.833371 | CaF2 |  |
| 41 | even asphere | -2636.41853 | 6 | air |  |
| 42 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.64407E-08 | -4.76678E-13 | 1.55729E-16 | -5.17698E-21 |
| 4 | 0 | 2.80731E-08 | 5.71906E-13 | 4.69828E-18 | 9.8805E-22 |
| 11 | 0 | 2.75486E-08 | -5.79812E-12 | 1.88014E-16 | -3.27703E-21 |
| 13 | 0 | -3.05645E-08 | -1.00924E-12 | 1.85962E-17 | -3.80314E-21 |
| 16 | 0 | 4.76746E-08 | -5.15517E-12 | -5.36543E-17 | 8.33063E-21 |
| 23 | 0 | -9.16646E-08 | 1.25088E-12 | -3.67721E-17 | -1.08975E-21 |
| 26 | 0 | -6.96241E-08 | 2.69136E-11 | -3.05398E-15 | 1.12606E-19 |
| 27 | 0 | 2.16592E-08 | 5.90674E-12 | 8.32609E-17 | -3.33598E-20 |
| 30 | 0 | 1.80772E-07 | 1.05754E-11 | 6.915E-16 | 1.89377E-20 |
| 32 | 0 | -1.73909E-08 | 5.0743E-12 | -9.89619E-17 | -1.82632E-20 |
| 37 | 0 | 7.64004E-08 | 8.73773E-12 | -2.8515E-16 | 4.81104E-20 |
| 41 | 0 | 1.45715E-07 | -1.24981E-10 | 7.04755E-14 | -1.14853E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.8 |  | 0.008 | printed | text |
| image | paraxial image behind the last surface of the table |  | 6 | mm | 0.01 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table names the aperture stop.
- The light makes two images on the way, near the field lenses between the three parts. The four
  mirrors have a hole or are cut off beside the axis; the table does not show this. A narrow
  rectangle of 22 x 5 mm beside the axis is used, so that no mirror shades the light in the middle.
- Aperture: the numerical aperture 0.8 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives this greatest image height.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.02 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
