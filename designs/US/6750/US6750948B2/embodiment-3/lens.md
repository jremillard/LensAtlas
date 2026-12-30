# Lithography system of mirrors, 157.6 nm, NA 0.6

- lens: US6750948B2/embodiment-3
- source: US6750948B2
- example: Table 3, in text.md
- type: lithography, mirrors and lenses
- elements: 9
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.6
- wavelength_um: 0.1576
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 157 nm, by Nikon, from the patent
"Projection optical system, projection exposure apparatus having the projection optical system,
projection method thereof, exposure method thereof and fabricating method for fabricating a device
using projection exposure apparatus". A lens stands before the mirrors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 157.6 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 263.4565 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.12.
- Field: image heights up to 19.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 2479.0687 | 40 | 1.5592380 |  |
| 2 | sphere | -383.545 | 565.2289 | air |  |
| 3 | even asphere | -887.4658 | -439.023 | mirror | mirror |
| 4 | even asphere | -2841.337 | 722.7922 | mirror | mirror |
| 5 | even asphere | -2891.3039 | -379.5252 | mirror | mirror |
| 6 | even asphere | 1110.0721 | 586.4748 | mirror | mirror |
| 7 | even asphere | 227.0279 | -349.3936 | mirror | mirror |
| 8 | even asphere | 501.9045 | 1126.2184 | mirror | mirror |
| 9 | even asphere | 1840.0726 | -501.4568 | mirror | mirror |
| 10 | even asphere | 643.9023 | 513.4757 | mirror | mirror |
| 11 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.6 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.30448E-09 | 1.13165E-13 | -1.39325E-18 | 6.71757E-23 | -1.78015E-28 | 0 |
| 3 | 0 | -9.00367E-12 | -1.70544E-15 | 2.22076E-19 | -2.01303E-23 | 7.12282E-28 | 0 |
| 4 | 0 | -6.84682E-10 | 2.67262E-14 | 2.74126E-19 | 8.28256E-24 | -9.54339E-28 | 0 |
| 5 | 0 | -2.0886E-10 | 1.31172E-15 | 1.84845E-20 | -4.08467E-25 | 2.36681E-30 | 0 |
| 6 | 0 | -7.33327E-11 | 6.71066E-16 | 1.15484E-21 | -3.80746E-26 | 2.79655E-31 | 0 |
| 7 | 0 | -5.25543E-09 | -3.16151E-12 | -2.6206E-16 | -3.35651E-20 | -2.91797E-24 | 0 |
| 8 | 0 | 1.4436E-11 | -2.14462E-16 | -1.67798E-21 | 9.06834E-27 | -7.63759E-32 | 2.25607E-37 |
| 9 | 0 | 2.77031E-09 | 1.70548E-14 | 1.37306E-19 | 1.89384E-24 | -5.47709E-33 | 7.47324E-34 |
| 10 | 0 | 6.51659E-11 | 2.1353E-16 | 5.23678E-22 | 1.82979E-27 | -1.14243E-33 | 3.10978E-38 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.2 |  | 0.0008 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.6. The one at the object is
  calculated with the magnification.
- Misprint: the sign of the term A of ASP1 is printed as 2.304e-09. -2.304e-09 is used. Only so do
  the rays meet in one point.
- Field: a narrow ring of the image, 18.0 to 19.0 mm from the axis.
- Some mirrors have a hole in the middle. The table of the patent also lists these holes as rows;
  they are left out here.
- With this correction the path difference on the axis at NA 0.6 is 0.98 of a wavelength. In the
  ring that is used it is about 300 wavelengths, so at least one more number of the table is
  misprinted, most likely in ASP1. With all signs of ASP1 reversed it falls to 17. The true numbers
  are not known.
- The table was read by an AI from the text of the patent and traced before it was taken.
