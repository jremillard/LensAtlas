# Lithography system of mirrors, 13.4 nm, NA 0.4

- lens: US6750948B2/embodiment-1
- source: US6750948B2
- example: Table 1, in text.md
- type: lithography, mirrors
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.166667
- numerical_aperture: 0.4
- wavelength_um: 0.0134
- reading: AI

## Description

A reduction system of six aspheric mirrors for extreme ultraviolet light of 13.4 nm, by Nikon, from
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

- Object at a distance of 229.7827 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.066667.
- Field: image heights up to 15.6.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -490.6822 | -81.8895 | mirror | mirror |
| 2 | even asphere | -952.9808 | 101.1397 | mirror | mirror |
| 3 | even asphere | 232.5288 | -212.2304 | mirror | mirror |
| 4 | even asphere | 370.8704 | 1218.4117 | mirror | mirror |
| 5 | even asphere | 1853.2366 | -616.013 | mirror | mirror |
| 6 | even asphere | 778.9512 | 626.013 | mirror | mirror |
| 7 | sphere | infinity |  |  | image |

All surfaces are mirrors.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.77519E-09 | 4.73841E-13 | -1.29002E-16 | 2.36639E-20 | -2.61697E-24 | 1.61937E-28 | -4.29843E-33 |
| 2 | 0 | 1.61875E-09 | 5.62543E-13 | -4.90434E-17 | 5.45619E-20 | -2.48455E-23 | 5.68776E-27 | -5.27294E-31 |
| 3 | 0 | -5.74815E-08 | 6.88376E-12 | 2.0096E-15 | -2.96733E-17 | 1.11935E-19 | -2.18345E-22 | 1.82877E-25 |
| 4 | 0 | -4.61168E-10 | -2.64132E-15 | -2.21826E-20 | 2.49734E-25 | -2.31176E-29 | 8.13793E-34 | -1.29461E-38 |
| 5 | 0 | 2.15021E-09 | 9.30299E-15 | 6.80563E-20 | 1.03608E-24 | -5.84E-29 | 3.81817E-33 | -9.15374E-38 |
| 6 | 0 | 4.67711E-11 | 8.24334E-17 | 1.57264E-22 | -2.45315E-29 | 6.27355E-33 | -6.45388E-38 | 3.10016E-43 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.166667 |  | 0.000667 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.4. The one at the object is
  calculated with the magnification.
- Misprint: the radius of surface 1 is printed as -14490.6822. -490.6822 is used. The magnification
  follows only so.
- Misprint: the sign of the term A of ASP5 is printed as -4.677e-11. 4.677e-11 is used. Only so do
  the rays meet in one point.
- Field: a narrow ring of the image, 15.0 to 15.6 mm from the axis.
- Some mirrors have a hole in the middle. The table of the patent also lists these holes as rows;
  they are left out here.
- With this correction the path difference on the axis at NA 0.4 is 0.19 of a wavelength. In the
  ring that is used it is 0.03 of a wavelength, so the rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
