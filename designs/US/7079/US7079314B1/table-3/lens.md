# Lithography lens for 158 nm with two mirrors, 4 times smaller, NA 0.75

- lens: US7079314B1/table-3
- source: US7079314B1
- example: Third embodiment, Table 3, FIG. 6, in text.md
- type: lithography, mirrors and lenses
- elements: 15
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.75
- wavelength_um: 0.1576
- reading: AI

## Description

A lens with mirrors for making chips, by Nikon. All parts stand on one straight axis, which makes it
easier to build than a folded one. Two mirrors in the first part keep the colors together and the
image flat; the lenses behind them make the small image. All lenses are of calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157.6 nm, the wavelength of the patent: CaF2 1.56.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 111.6078 from surface 1.
- Stop: not given in the text. Use surface 22. No expected value depends on it.
- Numerical aperture at the object 0.1875.
- Field: not given in the text.
- Image: surface 33, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 314.69351 | 28 | CaF2 |  |
| 2 | even asphere | -934.659 | 37 | air |  |
| 3 | even asphere | -639.17871 | 23 | CaF2 |  |
| 4 | sphere | -318.93314 | 245.76343 | air |  |
| 5 | even asphere | -108.60441 | 10 | CaF2 |  |
| 6 | sphere | -2160.76276 | 14.249561 | air |  |
| 7 | even asphere | -165.34978 | -14.249561 | mirror | concave mirror |
| 8 | sphere | -2160.76276 | -10 | CaF2 |  |
| 9 | even asphere | -108.60441 | -245.76343 | air |  |
| 10 | sphere | -318.93314 | -23 | CaF2 |  |
| 11 | even asphere | -639.17869 | -4.391997 | air |  |
| 12 | even asphere | -1183.44883 | 4.391997 | mirror | convex mirror |
| 13 | even asphere | -639.17869 | 23 | CaF2 |  |
| 14 | sphere | -318.93314 | 300.76342 | air |  |
| 15 | sphere | 756.86009 | 41 | CaF2 |  |
| 16 | even asphere | -412.30872 | 15.942705 | air |  |
| 17 | sphere | 382.45831 | 36 | CaF2 |  |
| 18 | sphere | 2411.92028 | 120.195566 | air |  |
| 19 | even asphere | 203.57233 | 23.670903 | CaF2 |  |
| 20 | sphere | 174.15615 | 417.834922 | air |  |
| 21 | even asphere | 164.52297 | 20 | CaF2 |  |
| 22 | sphere | 746.82563 | 20.284156 | air |  |
| 23 | even asphere | 93.5847 | 23 | CaF2 |  |
| 24 | sphere | 256.99945 | 21.338588 | air |  |
| 25 | even asphere | -129.21983 | 16 | CaF2 |  |
| 26 | sphere | -219.48522 | 1 | air |  |
| 27 | even asphere | 102.75126 | 19.5 | CaF2 |  |
| 28 | sphere | 593.3668 | 1 | air |  |
| 29 | even asphere | 83.17946 | 18.815833 | CaF2 |  |
| 30 | sphere | 197.09247 | 1 | air |  |
| 31 | even asphere | 110.23581 | 43.599536 | CaF2 |  |
| 32 | sphere | infinity | 9.1 | air |  |
| 33 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.29218E-08 | 9.4715E-13 | -1.28922E-17 | -1.90103E-21 | -3.86976E-26 | 0 |
| 3 | 0 | -1.08326E-08 | 9.24937E-13 | -3.26453E-17 | -3.42966E-21 | 1.32323E-26 | 0 |
| 5 | 0.495309 | 4.86675E-08 | 4.92347E-12 | -6.0649E-17 | 1.805E-19 | -7.66603E-24 | 1.3888E-27 |
| 7 | 1.132286 | 2.01E-08 | 1.0216E-12 | -2.09696E-17 | 1.26536E-20 | 4.29651E-25 | -1.60033E-30 |
| 9 | 0.495309 | 4.86675E-08 | 4.92347E-12 | -6.0649E-17 | 1.805E-19 | -7.66603E-24 | 1.3888E-27 |
| 11 | 0 | -1.08326E-08 | 9.24936E-13 | -3.26453E-17 | -3.42966E-21 | 1.32323E-26 | 0 |
| 12 | 0 | -1.83262E-11 | -2.46349E-13 | 1.47599E-17 | 1.82045E-21 | -1.1579E-26 | 0 |
| 13 | 0 | -1.08326E-08 | 9.24936E-13 | -3.26453E-17 | -3.42966E-21 | 1.32323E-26 | 0 |
| 16 | 0 | 3.6186E-09 | 8.93121E-15 | 1.35118E-19 | -7.35265E-24 | 1.51108E-28 | 0 |
| 19 | 0 | -6.66118E-09 | -2.25767E-13 | -7.90187E-20 | -4.60596E-22 | 2.10563E-26 | -5.70908E-31 |
| 21 | 0 | 1.53241E-08 | 6.10531E-13 | 2.52256E-16 | -1.50451E-21 | 3.2667E-24 | -1.32886E-28 |
| 23 | 0 | -2.67761E-08 | 9.70828E-13 | 1.17557E-16 | 7.18106E-20 | -1.62733E-23 | 5.86684E-27 |
| 25 | 0 | -5.8869E-09 | 4.61959E-13 | 1.30813E-15 | -8.49445E-20 | -1.23125E-23 | 2.90566E-27 |
| 27 | 0 | -8.62905E-08 | -1.19006E-11 | -1.24879E-15 | -3.67913E-19 | -4.51018E-23 | 1.19726E-27 |
| 29 | 0.111409 | -3.93239E-08 | -7.23984E-12 | -6.79503E-15 | -1.15217E-18 | -7.63652E-23 | 3.81047E-26 |
| 31 | 0 | 8.50436E-09 | 1.26341E-11 | 1.68625E-14 | 7.82396E-18 | -2.33726E-21 | 3.33624E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| na_image | numerical aperture at the image | axis | 0.75 |  | 0.0075 | printed | text |
| image | paraxial image behind the last surface of the table |  | 9.1 | mm | 0.15 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it in the second part of the lens, near the pupil, and says that the image
  side is telecentric. With the stop at surface 22 the middle rays reach the image nearly straight,
  so that is the best guess.
- The distance from the mask to the first lens is not printed. It is calculated so that the first
  part of the lens has the printed magnification of 1.4453.
- The lens has two images: one between the two parts and one on the wafer. The mirrors have no hole
  in the table; the light passes them beside the axis or through an opening.
- Correction: for surface 31 the constant A is printed as 0.850436 x 10^-9. With 10^-8 the path
  difference on the axis falls from 6 waves to 0.3, so this value is used.
- The table gives a reduction of 0.2518 instead of the printed 1/4, and the image lies at 9.0 mm
  instead of 9.1 mm. So one more small misprint is likely in the second part of the lens; it was not
  found.
- Aperture: the numerical aperture 0.75 at the image is printed. The one at the object is this times
  the magnification.
- The distances add up to 1349.65 mm with the calculated one, and the patent uses 1350 mm. Light from
  points beside the axis meets within 0.6 to 1 micrometer (rms radius). Both speak for the misprint too.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.3 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
