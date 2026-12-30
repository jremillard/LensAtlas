# Lithography lens with mirrors, 157 nm, NA 0.75, table 8

- lens: US6665126B2/embodiment-8
- source: US6665126B2
- example: Table 8, in text.md
- type: lithography, mirrors and lenses
- elements: 21
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.75
- wavelength_um: 0.15713
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 157 nm, by Zeiss, from the patent
"Projection exposure lens with aspheric elements". Flat mirrors fold the light to a concave mirror
and back.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 157.1 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 34 from surface 1.
- Stop: surface 38.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.7.
- Image: surface 49, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 276.26597 | 35 | 1.559710 |  |
| 2 | even asphere | 1021.75438 | 95 | air |  |
| 3 | sphere | infinity | 423.855836 | air |  |
| 4 | sphere | infinity | 0 | air |  |
| 5 | sphere | 372.37592 | 22 | 1.559710 |  |
| 6 | sphere | 668.85257 | 37.501319 | air |  |
| 7 | sphere | -230.2774 | 13 | 1.559710 |  |
| 8 | sphere | -2918.43592 | 38.09368 | air |  |
| 9 | sphere | -184.07315 | 14 | 1.559710 |  |
| 10 | sphere | -413.16131 | 19.545452 | air |  |
| 11 | sphere | infinity | 1e-05 | mirror | plane mirror |
| 12 | sphere | 248.15084 | 19.545452 | mirror | mirror |
| 13 | sphere | 413.16131 | 14 | 1.559710 |  |
| 14 | sphere | 184.07315 | 38.09368 | air |  |
| 15 | sphere | 2918.43592 | 13 | 1.559710 |  |
| 16 | sphere | 230.2774 | 37.501319 | air |  |
| 17 | sphere | -668.85257 | 22 | 1.559710 |  |
| 18 | sphere | -372.37592 | 0 | air |  |
| 19 | sphere | infinity | 405.855836 | air |  |
| 20 | sphere | infinity | 27 | air |  |
| 21 | sphere | infinity | 10.680479 | air |  |
| 22 | sphere | infinity | 60 | air |  |
| 23 | sphere | infinity | 0 | air |  |
| 24 | sphere | 434.25844 | 35 | 1.559710 |  |
| 25 | sphere | -397.82211 | 175 | air |  |
| 26 | even asphere | -156.64549 | 20 | 1.559710 |  |
| 27 | sphere | -245.97649 | 1 | air |  |
| 28 | even asphere | 461.2313 | 40 | 1.559710 |  |
| 29 | sphere | 4028.48297 | 10.220682 | air |  |
| 30 | sphere | 421.79876 | 35.000041 | 1.559710 |  |
| 31 | even asphere | 1133.21969 | 323.036498 | air |  |
| 32 | sphere | 195.44558 | 14.999813 | 1.559710 |  |
| 33 | sphere | 143.55672 | 24.205075 | air |  |
| 34 | sphere | 263.40415 | 39.902984 | 1.559710 |  |
| 35 | sphere | -1526.30319 | 3.439634 | air |  |
| 36 | sphere | 167.78607 | 29.120237 | 1.559710 |  |
| 37 | even asphere | 403.43077 | 13.299521 | air |  |
| 38 | sphere | infinity | 29.339697 | air | stop |
| 39 | sphere | -259.64858 | 30.669679 | 1.559710 |  |
| 40 | even asphere | -231.31755 | 1.374343 | air |  |
| 41 | even asphere | 365.96245 | 51.763916 | 1.559710 |  |
| 42 | sphere | -578.98949 | 1.5 | air |  |
| 43 | sphere | 134.74918 | 36.384686 | 1.559710 |  |
| 44 | even asphere | 163.80998 | 0.5 | air |  |
| 45 | sphere | 105.20708 | 35.374148 | 1.559710 |  |
| 46 | sphere | 2493.20162 | 1 | air |  |
| 47 | sphere | 357.29743 | 36.324916 | 1.559710 |  |
| 48 | even asphere | -759.96556 | 12.069863 | air |  |
| 49 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.1 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.48017E-08 | 4.4707E-13 | 5.03629E-19 | -2.32159E-21 | 2.32819E-25 | -7.64889E-30 |
| 26 | 0 | 1.14541E-08 | 5.14029E-13 | -6.58251E-18 | 1.91605E-21 | 6.83757E-26 | 0 |
| 28 | 0 | -1.01414E-08 | 1.10548E-13 | 1.86983E-17 | -1.70111E-21 | 2.16455E-26 | 0 |
| 31 | 0 | 6.73083E-09 | 1.50516E-13 | 7.22292E-18 | 6.30701E-23 | -5.06831E-26 | 1.26917E-30 |
| 37 | 0 | 2.13702E-08 | -2.56444E-13 | 8.55972E-18 | -4.04743E-21 | 3.09335E-25 | -1.69687E-29 |
| 40 | 0 | 2.47745E-08 | -1.43625E-12 | 1.49412E-16 | -1.03761E-20 | 4.40576E-25 | 0 |
| 41 | 0 | -2.33481E-09 | -1.14992E-12 | 7.87872E-17 | -8.17596E-21 | 1.90478E-25 | 0 |
| 44 | 0 | -3.22326E-08 | 8.19328E-12 | 3.16811E-16 | 3.70077E-20 | 5.52969E-26 | 0 |
| 48 | 0 | 3.64257E-08 | 1.393E-11 | -1.41126E-14 | 6.77942E-18 | -7.80604E-22 | -1.96532E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.2 |  | 0.0008 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.75. The one at the object is
  calculated with the magnification.
- Index: not printed. 1.559710 for calcium fluoride at 157.13 nm is used.
- Field: a slit of 22 x 7 mm, 4.62 mm off the axis at the image.
- Straight drawing: the folding mirrors stand at an angle in the patent. The table has them straight
  on one axis.
- With NA 0.75 the path difference on the axis is 0.023 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
- A14 of surface 48: the text prints -196532E-24, without a decimal point. -0.196532E-24 is taken,
  like the numbers beside it.
