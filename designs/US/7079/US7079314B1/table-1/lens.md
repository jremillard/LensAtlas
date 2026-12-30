# Lithography lens for 193 nm with two mirrors, 4 times smaller, NA 0.75

- lens: US7079314B1/table-1
- source: US7079314B1
- example: First embodiment, Table 1, FIG. 2, in text.md
- type: lithography, mirrors and lenses
- elements: 17
- surfaces: sphere, even asphere, mirror
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.75
- wavelength_um: 0.1933
- reading: AI

## Description

A lens with mirrors for making chips, by Nikon. All parts stand on one straight axis, which makes it
easier to build than a folded one. Two mirrors in the first part keep the colors together and the
image flat; the lenses behind them make the small image. The lenses are of quartz glass, and some of
calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193.3 nm, the wavelength of the patent: SiO2 1.5603261 and CaF2 1.5014548.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 75.1468 from surface 1.
- Stop: not given in the text. Use surface 18. No expected value depends on it.
- Numerical aperture at the object 0.1875.
- Field: not given in the text.
- Image: surface 34, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -211.97583 | 30 | SiO2 |  |
| 2 | sphere | -354.80161 | 35.347349 | air |  |
| 3 | sphere | -8888.21083 | 38 | SiO2 |  |
| 4 | sphere | -227.7996 | 0.944905 | air |  |
| 5 | even asphere | 303.84978 | 27.415767 | SiO2 |  |
| 6 | sphere | 237634.15996 | 30 | air |  |
| 7 | sphere | infinity | 214.776416 | air |  |
| 8 | sphere | -348.87932 | 12 | SiO2 |  |
| 9 | sphere | 4267.07121 | 5.579827 | air |  |
| 10 | even asphere | -362.2491 | -5.579827 | mirror | concave mirror |
| 11 | sphere | 4267.07087 | -12 | SiO2 |  |
| 12 | sphere | -348.87932 | -214.776416 | air |  |
| 13 | even asphere | 642.80918 | 246.776416 | mirror | concave mirror |
| 14 | sphere | 208.71115 | 33 | SiO2 |  |
| 15 | sphere | -2529.7293 | 257.546203 | air |  |
| 16 | even asphere | -1810.41832 | 14.5 | SiO2 |  |
| 17 | sphere | 851.98207 | 220.408225 | air |  |
| 18 | sphere | 15200.59096 | 30 | SiO2 |  |
| 19 | sphere | -268.76515 | 0.2 | air |  |
| 20 | even asphere | 434.96005 | 36.013163 | CaF2 |  |
| 21 | sphere | -345.83883 | 10.489902 | air |  |
| 22 | sphere | -215.91874 | 20 | SiO2 |  |
| 23 | sphere | -619.95152 | 0.2 | air |  |
| 24 | sphere | 415.08345 | 40 | SiO2 |  |
| 25 | sphere | -1275.90912 | 26.28809 | air |  |
| 26 | sphere | 324.91386 | 35 | SiO2 |  |
| 27 | even asphere | -740.00769 | 5.214992 | air |  |
| 28 | sphere | 140.9106 | 34 | SiO2 |  |
| 29 | sphere | 1406.88948 | 0.5 | air |  |
| 30 | sphere | 355.40083 | 17.506069 | SiO2 |  |
| 31 | sphere | 98.27403 | 1.561573 | air |  |
| 32 | sphere | 105.27944 | 75.940555 | SiO2 |  |
| 33 | sphere | 1597.37798 | 8 | air |  |
| 34 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.5603261; CaF2 is calcium fluoride with the index 1.5014548. A
mirror sends the light back into the material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 7.43561E-09 | -2.30589E-13 | -1.15168E-18 | -7.53145E-23 | 0 |
| 10 | 3.26027 | 8.5911E-09 | 3.51935E-13 | -1.00064E-16 | 3.1817E-20 | -4.89883E-24 |
| 13 | 1.84047 | 1.98825E-09 | 5.56479E-14 | 5.97091E-19 | 4.92729E-23 | -1.0346E-27 |
| 16 | 0 | -8.85983E-08 | -2.00044E-12 | -5.70861E-17 | 4.56578E-23 | -4.93085E-26 |
| 20 | 0 | -1.6138E-08 | 1.53066E-13 | 1.08604E-18 | 3.19975E-22 | -1.0108E-26 |
| 27 | 0 | 1.3833E-08 | 1.94125E-13 | -2.5886E-19 | -1.96062E-23 | 3.63539E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.75 |  | 0.0075 | printed | text |
| image | paraxial image behind the last surface of the table |  | 8 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it in the second part of the lens, near the pupil, and says that the image
  side is telecentric. With the stop at surface 18 the middle rays reach the image nearly straight,
  so that is the best guess.
- The distance from the mask to the first lens is not printed, and the last distance of the table,
  12.9205 mm, is not where the image lies. With 8 mm behind the last lens and the length of 1350 mm
  that the patent uses for its condition (1), image, reduction and the printed magnification of the
  first part (1.1454) all follow.
- The lens has two images: one between the two parts and one on the wafer. The mirrors have no hole
  in the table; the light passes them beside the axis or through an opening.
- Aperture: the numerical aperture 0.75 at the image is printed. The one at the object is this times
  the magnification.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.04 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
