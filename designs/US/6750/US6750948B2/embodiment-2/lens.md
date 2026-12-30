# Lithography system of mirrors, 13.4 nm, NA 0.55

- lens: US6750948B2/embodiment-2
- source: US6750948B2
- example: Table 2, in text.md
- type: lithography, mirrors
- elements: 8
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.166667
- numerical_aperture: 0.55
- wavelength_um: 0.0134
- reading: AI

## Description

A reduction system of 8 aspheric mirrors for extreme ultraviolet light of 13.4 nm, by Nikon, from
the patent "Projection optical system, projection exposure apparatus having the projection optical
system, projection method thereof, exposure method thereof and fabricating method for fabricating a
device using projection exposure apparatus". Only a narrow ring around the axis is used.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Only mirrors, so no index is needed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 746.6105 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.091667.
- Field: image heights up to 18.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -723.0529 | -440.5503 | mirror | mirror |
| 2 | even asphere | -1745.5483 | 762.3215 | mirror | mirror |
| 3 | even asphere | -3209.6344 | -402.0086 | mirror | mirror |
| 4 | even asphere | 1082.6683 | 580.5244 | mirror | mirror |
| 5 | even asphere | 201.6806 | -353.518 | mirror | mirror |
| 6 | even asphere | 502.6918 | 1138.3409 | mirror | mirror |
| 7 | even asphere | 1895.6942 | -501.0113 | mirror | mirror |
| 8 | even asphere | 644.826 | 513.0113 | mirror | mirror |
| 9 | sphere | infinity |  |  | image |

All surfaces are mirrors.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.00941E-10 | -3.38154E-16 | -7.9315E-20 | 2.23178E-23 | -2.13046E-27 | 0 |
| 2 | 0 | -2.11134E-09 | 1.8371E-14 | -2.43647E-18 | 1.65197E-22 | -8.27104E-27 | 0 |
| 3 | 0 | -4.06226E-10 | -1.69785E-15 | 1.94147E-20 | -1.12776E-25 | 2.62277E-31 | 0 |
| 4 | 0 | -1.97872E-10 | -6.72995E-16 | -1.23672E-21 | 4.10935E-27 | -3.86642E-32 | 0 |
| 5 | 0 | -1.19524E-08 | 3.97155E-13 | 4.27744E-17 | -2.22397E-20 | 5.37147E-25 | 0 |
| 6 | 0 | 3.37816E-11 | 1.1785E-16 | 1.24652E-21 | -6.08219E-27 | 2.39759E-31 | -4.01656E-37 |
| 7 | 0 | 2.63882E-09 | 1.33848E-14 | 1.1081E-19 | 9.23515E-25 | 1.67508E-29 | 1.05644E-34 |
| 8 | 0 | 6.24436E-11 | 1.99597E-16 | 5.07446E-22 | 1.55185E-27 | 5.76561E-34 | 2.38959E-38 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.166667 |  | 0.000667 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.55. The one at the object is
  calculated with the magnification.
- Misprint: the term A of ASP5 is printed as -1.195e-09. -1.195e-08 is used. Only so do the rays
  meet in one point.
- Field: a narrow ring of the image, 17.4 to 18.0 mm from the axis.
- Some mirrors have a hole in the middle. The table of the patent also lists these holes as rows;
  they are left out here.
- With NA 0.55 the path difference on the axis is 9.4 wavelengths. The system is corrected for the
  ring of its field only. There it is less than 0.1 of a wavelength and the magnification is 1/6, so
  the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
