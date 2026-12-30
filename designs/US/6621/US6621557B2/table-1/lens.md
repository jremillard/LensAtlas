# Lithography lens with two mirrors, 157 nm, NA 0.75

- lens: US6621557B2/table-1
- source: US6621557B2
- example: Table 1, in text.md
- type: lithography, mirrors and lenses
- elements: 12
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.75
- wavelength_um: 0.1576
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 157 nm, by Nikon, from the patent
"Projection exposure apparatus and exposure methods". Two mirrors with a hole in the middle fold the
light on one straight axis. The light passes some surfaces near the mirrors more than once, and the
table lists each pass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 157.6 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 90 from surface 1.
- Stop: surface 9.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 13.2.
- Image: surface 24, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -1040.1889 | 16.8787 | 1.56 |  |
| 2 | sphere | -284.5252 | 441.086 | air |  |
| 3 | even asphere | 248.9993 | 31.6042 | 1.56 |  |
| 4 | sphere | 1868.1161 | 86.0264 | air |  |
| 5 | even asphere | -256.4757 | 15 | 1.56 |  |
| 6 | sphere | -1079.5886 | 1.0001 | air |  |
| 7 | even asphere | 160.4237 | 39.0505 | 1.56 |  |
| 8 | sphere | 1268.4783 | 3.7 | air |  |
| 9 | sphere | infinity | 70.0471 | air | stop |
| 10 | even asphere | -129.2757 | 15 | 1.56 |  |
| 11 | sphere | -277.5549 | 78.6066 | air |  |
| 12 | even asphere | -1494.7189 | 45 | 1.56 |  |
| 13 | sphere | -238.2212 | 91.8347 | air |  |
| 14 | even asphere | 365.9254 | 18.9298 | 1.56 |  |
| 15 | sphere | -701.6534 | 129.1513 | air |  |
| 16 | sphere | 4243.7172 | 16.9695 | 1.56 |  |
| 17 | even asphere | -216.4772 | 290.1728 | air |  |
| 18 | even asphere | -2125.3388 | 59.9425 | 1.56 |  |
| 19 | sphere | 5996.9618 | -59.9425 | mirror | mirror |
| 20 | even asphere | -2125.3388 | -230.3293 | air |  |
| 21 | sphere | 350.1412 | 230.3293 | mirror | mirror |
| 22 | even asphere | -2125.3388 | 59.9425 | 1.56 |  |
| 23 | sphere | 5996.9618 | 10 | air |  |
| 24 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.6 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 8.50114E-09 | 9.40854E-14 | 3.85092E-18 | -5.46679E-22 | 0 | 0 |
| 3 | 0 | -1.42904E-10 | 6.60616E-14 | 3.65786E-18 | -1.09842E-22 | 4.97484E-27 | 0 |
| 5 | 0 | 5.80903E-09 | 1.21604E-13 | 1.20391E-17 | 1.4544E-22 | 6.87071E-27 | 0 |
| 7 | 0 | -6.83384E-09 | 5.93636E-13 | 6.46685E-18 | 5.93586E-22 | 9.08641E-26 | 0 |
| 10 | 0 | -1.19158E-08 | 5.20234E-12 | 1.6841E-16 | 6.16591E-21 | -3.28458E-25 | 0 |
| 12 | 0 | 3.04547E-08 | -2.21766E-12 | 1.10527E-16 | -3.25713E-21 | 1.29445E-25 | 0 |
| 14 | 0 | -3.768E-08 | 1.05958E-13 | -2.08225E-17 | 1.53887E-21 | -1.62147E-25 | 0 |
| 17 | 0 | 1.0716E-08 | -1.20868E-13 | -2.81385E-18 | 2.81683E-21 | 0 | 0 |
| 18 | 91.723346 | 5.77862E-10 | -2.56941E-14 | 1.81191E-18 | -4.17947E-23 | 1.10317E-27 | -1.11337E-32 |
| 20 | 91.723346 | 5.77862E-10 | -2.56941E-14 | 1.81191E-18 | -4.17947E-23 | 1.10317E-27 | -1.11337E-32 |
| 22 | 91.723346 | 5.77862E-10 | -2.56941E-14 | 1.81191E-18 | -4.17947E-23 | 1.10317E-27 | -1.11337E-32 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.75. The one at the object is
  calculated with the magnification.
- Field: the image circle has a diameter of 26.4 mm.
- With NA 0.75 the path difference on the axis is 0.014 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
