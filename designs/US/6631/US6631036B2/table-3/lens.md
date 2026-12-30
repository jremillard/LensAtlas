# Lithography lens with two pierced mirrors for 157 nm, NA 0.8

- lens: US6631036B2/table-3
- source: US6631036B2
- example: Table 3, FIG. 7, in text.md
- type: lithography, mirrors and lenses
- elements: 39
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.8
- wavelength_um: 0.15763
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss. The first part has two
concave mirrors with a hole in the middle, which face each other as in a microscope objective with
mirrors. It makes an image, and a second part of lenses only focuses it on the wafer. The middle of
the beam is lost at the holes. All lenses are of calcium fluoride and many surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157.63 nm, the wavelength of the patent: CaF2 1.55841. The gas between the
  lenses has an index of its own: HE 0.99971.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 26.122 from surface 1, in a medium HE.
- Stop: surface 29.
- Numerical aperture at the object 0.2.
- Field: image heights up to 11.4.
- Image: surface 82, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -204.364 | 4 | CaF2 |  |
| 2 | sphere | -13179.432 | 7.35 | HE |  |
| 3 | sphere | -184.672 | 4.011 | CaF2 |  |
| 4 | sphere | -1226.241 | 0.753 | HE |  |
| 5 | sphere | 259.607 | 26.956 | CaF2 |  |
| 6 | sphere | -147.776 | 0.75 | HE |  |
| 7 | sphere | 125.704 | 11.38 | CaF2 |  |
| 8 | sphere | 178.234 | 0.75 | HE |  |
| 9 | sphere | 111.88 | 29.403 | CaF2 |  |
| 10 | sphere | -380.095 | 3.03 | HE |  |
| 11 | even asphere | -235.417 | 17.184 | CaF2 |  |
| 12 | sphere | 82.808 | 0.75 | HE |  |
| 13 | sphere | 67.123 | 8.979 | CaF2 |  |
| 14 | sphere | 69.627 | 17.234 | HE |  |
| 15 | sphere | 281.12 | 6.567 | CaF2 |  |
| 16 | sphere | 272.393 | 0.758 | HE |  |
| 17 | sphere | 115.088 | 36.934 | CaF2 |  |
| 18 | sphere | 389.484 | 0.75 | HE |  |
| 19 | sphere | 88.823 | 4.097 | CaF2 |  |
| 20 | sphere | 73.172 | 15.989 | HE |  |
| 21 | sphere | -1528.771 | 10.066 | CaF2 |  |
| 22 | sphere | 217.517 | 13.37 | HE |  |
| 23 | sphere | -89.601 | 7.977 | CaF2 |  |
| 24 | sphere | -76.531 | 9.154 | HE |  |
| 25 | sphere | -50.697 | 4.001 | CaF2 |  |
| 26 | even asphere | 259.195 | 189.734 | HE |  |
| 27 | sphere | infinity | 189.734 | HE | plane of the opening |
| 28 | even asphere | -814.1 | -189.734 | mirror | concave mirror |
| 29 | sphere | infinity | -189.734 | HE | stop |
| 30 | even asphere | 911.247 | 189.734 | mirror | concave mirror |
| 31 | sphere | infinity | 189.734 | HE | plane of the opening |
| 32 | even asphere | -276.266 | 4 | CaF2 |  |
| 33 | sphere | 52.152 | 32.685 | HE |  |
| 34 | sphere | -80.264 | 6.728 | CaF2 |  |
| 35 | sphere | -77.215 | 0.85 | HE |  |
| 36 | sphere | -1419.828 | 32.679 | CaF2 |  |
| 37 | sphere | -147.648 | 5.801 | HE |  |
| 38 | sphere | -78.453 | 7.489 | CaF2 |  |
| 39 | sphere | -70.298 | 0.75 | HE |  |
| 40 | sphere | -84.334 | 6.166 | CaF2 |  |
| 41 | sphere | -98.563 | 2.147 | HE |  |
| 42 | sphere | -80.891 | 21.397 | CaF2 |  |
| 43 | sphere | -151.52 | 0.75 | HE |  |
| 44 | sphere | 242.014 | 45.863 | CaF2 |  |
| 45 | even asphere | -145.419 | 22.791 | HE |  |
| 46 | sphere | infinity | 43.06 | HE |  |
| 47 | sphere | -77.276 | 4 | CaF2 |  |
| 48 | sphere | -95.689 | 0.751 | HE |  |
| 49 | sphere | -894.688 | 22.703 | CaF2 |  |
| 50 | even asphere | 427.406 | 0.75 | HE |  |
| 51 | sphere | 143.694 | 24.676 | CaF2 |  |
| 52 | sphere | -346.67 | 2.353 | HE |  |
| 53 | sphere | 347.126 | 29.393 | CaF2 |  |
| 54 | sphere | -10246.191 | 11.34 | HE |  |
| 55 | sphere | 479.165 | 15.8 | CaF2 |  |
| 56 | sphere | 634.264 | 23.35 | HE |  |
| 57 | sphere | -81.257 | 4 | CaF2 |  |
| 58 | sphere | -299.826 | 0.75 | HE |  |
| 59 | sphere | 128.827 | 26.561 | CaF2 |  |
| 60 | sphere | -250.11 | 0.783 | HE |  |
| 61 | sphere | 213.461 | 33.162 | CaF2 |  |
| 62 | sphere | -4384.454 | 9.042 | HE |  |
| 63 | even asphere | -1171.671 | 24.405 | CaF2 |  |
| 64 | sphere | 1409.721 | 14.203 | HE |  |
| 65 | sphere | -79.418 | 7.954 | CaF2 |  |
| 66 | sphere | -174.125 | 8.406 | HE |  |
| 67 | sphere | -85.986 | 6.344 | CaF2 |  |
| 68 | sphere | -94.556 | 0.75 | HE |  |
| 69 | sphere | infinity | 0.75 | HE |  |
| 70 | sphere | 128.15 | 4.001 | CaF2 |  |
| 71 | even asphere | 99.397 | 2.565 | HE |  |
| 72 | even asphere | 116.72 | 23.743 | CaF2 |  |
| 73 | sphere | -265.459 | 0.75 | HE |  |
| 74 | sphere | 220.793 | 18.648 | CaF2 |  |
| 75 | even asphere | -192.915 | 0.751 | HE |  |
| 76 | sphere | 55.415 | 43.719 | CaF2 |  |
| 77 | sphere | 48.232 | 2.666 | HE |  |
| 78 | sphere | 37.843 | 13.583 | CaF2 |  |
| 79 | sphere | 77.482 | 0.896 | HE |  |
| 80 | sphere | 61.588 | 9.014 | CaF2 |  |
| 81 | sphere | 233.027 | 5.644 | HE |  |
| 82 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.55841. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 11 | 3.5655174 | 1.5941037E-08 | 9.6910024E-12 | -2.9667446E-16 | -7.513476E-21 | 2.3201689E-24 | 0 | 0 |
| 26 | -10.533915 | -7.2496631E-08 | 2.0291781E-11 | 1.8802667E-15 | -8.7496739E-19 | 1.6931003E-22 | 0 | 0 |
| 28 | -1.0403493 | -4.6172738E-11 | -1.6564929E-16 | -7.0327359E-22 | -8.1962168E-27 | -4.5936066E-32 | 2.1304185E-37 | -5.2885258E-43 |
| 30 | -0.90462794 | 6.1589335E-11 | -9.9618097E-17 | -1.507405E-21 | -5.9501931E-27 | -8.479544E-32 | 5.389473E-37 | -2.457441E-42 |
| 32 | -17.991421 | 7.1606296E-08 | 2.3478051E-11 | -4.0794656E-15 | 3.6651471E-19 | -1.1647746E-26 | 0 | 0 |
| 45 | 0.60011244 | -3.5169342E-08 | -6.7663528E-14 | 3.8862014E-17 | 3.2328468E-20 | -1.1833423E-26 | 0 | 0 |
| 50 | 5.9773913 | 7.2018537E-08 | -2.9776268E-12 | -4.8226961E-16 | -3.8507853E-20 | -1.1803439E-26 | 0 | 0 |
| 63 | 43.945072 | -1.2967192E-08 | -4.9061612E-11 | 4.6537935E-15 | -1.4128061E-18 | -1.1832348E-26 | 0 | 0 |
| 71 | 0 | 5.0542683E-09 | 4.397062E-12 | 1.1571425E-15 | 0 | 6.830163E-32 | -1.7989521E-26 | 0 |
| 72 | 0 | 1.3648875E-09 | 3.2734237E-12 | 4.5669863E-16 | 5.735576E-19 | -7.0177433E-32 | -2.4434494E-26 | 0 |
| 75 | -4.9528308 | 3.3069223E-08 | 6.088797E-12 | 6.0414574E-16 | 3.2086865E-20 | 6.8929248E-24 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.8 |  | 0.008 | printed | text |
| image | paraxial image behind the last surface of the table |  | 5.644 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the last distance is printed as 5.544. The table gives 5.643, so 5.644 is taken, the
  number of the first embodiment.
- EX in the patent works as K = -EX.
- The index of calcium fluoride, 1.55841, is printed in the text (22), measured against nitrogen.
  The spaces are filled with helium. Its index against nitrogen, 0.99971, is not printed; it is the
  value of other patents of the time, and the image is sharp with both.
- The numbers 28 and 32 are missing in the list of surfaces. The distances fit only with two planes
  there, one in front of each mirror pass, at 189.734 mm. They are filled in.
- Aperture: the numerical aperture 0.8 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives the image diameter, 22.8 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.04 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
