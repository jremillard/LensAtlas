# Lithography lens with two mirrors on one axis for 157 nm, 5 times smaller, NA 0.6

- lens: US6995918B2/example-7
- source: US6995918B2
- example: Example 7, Table 7, FIG. 14, in text.md
- type: lithography, mirrors and lenses
- elements: 11
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.6
- wavelength_um: 0.157
- reading: AI

## Description

A reducing lens for chip making, by Canon. Two mirrors and 9 lenses of calcium fluoride stand on one
straight axis. The field is an arc beside the axis, so the light passes beside the first mirror, and
no beam splitter is needed. An image is made on the way and focused on the wafer by the last group
of lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157 nm, the wavelength of the patent: CaF2 1.56.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 50 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.12.
- Field: image heights up to 14.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 586.085 | 16.642 | CaF2 |  |
| 2 | even asphere | -710.026 | 244.154 | air |  |
| 3 | even asphere | -293.735 | -213.13 | mirror | concave mirror |
| 4 | even asphere | 634.175 | 224.502 | mirror | concave mirror |
| 5 | sphere | 692.102 | 18.31 | CaF2 |  |
| 6 | even asphere | -893.803 | 0.1 | air |  |
| 7 | sphere | 223.331 | 68.784 | CaF2 |  |
| 8 | sphere | 726.029 | 73.396 | air |  |
| 9 | even asphere | 244.65 | 29.831 | CaF2 |  |
| 10 | sphere | 754.199 | 319.081 | air |  |
| 11 | sphere | 213.429 | 15 | CaF2 |  |
| 12 | even asphere | 104.913 | 106.241 | air |  |
| 13 | sphere | infinity | 20 | air | stop |
| 14 | sphere | 712.703 | 86.305 | CaF2 |  |
| 15 | even asphere | -278.062 | 3.439 | air |  |
| 16 | even asphere | 182.736 | 24.81 | CaF2 |  |
| 17 | sphere | -564.68 | 0.782 | air |  |
| 18 | even asphere | 157.087 | 23.136 | CaF2 |  |
| 19 | sphere | 1255.657 | 1.227 | air |  |
| 20 | sphere | 87.955 | 50.999 | CaF2 |  |
| 21 | even asphere | 123.472 | 35.13 | air |  |
| 22 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.201613E-08 | 3.554666E-13 | -3.442541E-16 | 8.565884E-20 | -1.071073E-23 | 5.20712E-28 |
| 3 | -1.672235 | 2.280202E-08 | -7.033732E-13 | 3.718998E-17 | -2.8623E-21 | 1.492277E-25 | -2.707991E-30 |
| 4 | -1.049283 | 1.235688E-08 | -1.490507E-12 | 7.744144E-16 | -3.61288E-19 | 9.419452E-23 | -9.922151E-27 |
| 6 | 0 | 2.918278E-08 | 4.292516E-15 | 6.272355E-18 | -7.663849E-22 | 4.479081E-26 | -7.629337E-31 |
| 9 | 0 | 1.320709E-08 | -8.609941E-13 | 1.501924E-17 | -1.136497E-21 | 4.453112E-26 | -1.452102E-30 |
| 12 | 0 | 1.980383E-07 | 2.532422E-11 | 3.138382E-15 | 4.147537E-19 | 2.365835E-23 | 1.782122E-26 |
| 15 | 0 | -1.871714E-08 | -6.639558E-12 | 2.88745E-16 | -2.996064E-20 | 2.959532E-24 | -6.2984E-29 |
| 16 | 0 | -3.265199E-08 | -6.424945E-12 | -9.334562E-16 | 5.226456E-20 | 3.674846E-26 | 1.155101E-28 |
| 18 | 0 | -2.362902E-08 | -2.527146E-12 | 1.65638E-15 | 2.693269E-20 | -6.493817E-24 | -4.440784E-28 |
| 21 | 0 | 2.563403E-08 | -8.361181E-11 | -1.336716E-15 | 7.803202E-18 | 3.786297E-22 | -7.589609E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the term B of surface 21 is printed as -6.361181e-11. With -8.361181e-11 the path
  difference falls from 7 to 0.01 wavelength.
- Correction: the text says that the distance to the image is 31.0 mm. The table gives 35.13 mm, and
  the printed whole length of 1199 mm fits only with that. So 35.13 is taken.
- The index 1.56 of calcium fluoride (fluorite) is the one printed in the table.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an arc with image heights from 8.4 to 14 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
