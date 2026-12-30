# Lithography lens with two mirrors on one axis for 157 nm, 5 times smaller, NA 0.6

- lens: US6995918B2/example-4
- source: US6995918B2
- example: Example 4, Table 4, FIG. 7, in text.md
- type: lithography, mirrors and lenses
- elements: 8
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.6
- wavelength_um: 0.157
- reading: AI

## Description

A reducing lens for chip making, by Canon. Two mirrors and 6 lenses of calcium fluoride stand on one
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

- Object at a distance of 81.211 from surface 1.
- Stop: surface 9.
- Numerical aperture at the object 0.12.
- Field: image heights up to 15.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 2240.555 | 47 | CaF2 |  |
| 2 | even asphere | -312.927 | 1 | air |  |
| 3 | sphere | 209.677 | 34.603 | CaF2 |  |
| 4 | even asphere | -314.137 | 150.769 | air |  |
| 5 | even asphere | -819.717 | -140.769 | mirror | concave mirror |
| 6 | even asphere | 277.686 | 889.917 | mirror | concave mirror |
| 7 | even asphere | 1806.318 | 19.445 | CaF2 |  |
| 8 | sphere | -583.025 | 1 | air |  |
| 9 | sphere | infinity | 73.85 | air | stop |
| 10 | even asphere | 197.078 | 35.504 | CaF2 |  |
| 11 | sphere | 879.977 | 1 | air |  |
| 12 | even asphere | 126.409 | 28.494 | CaF2 |  |
| 13 | sphere | 168.675 | 98.9 | air |  |
| 14 | even asphere | 121.885 | 21.036 | CaF2 |  |
| 15 | sphere | 905.776 | 68.84 | air |  |
| 16 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.706794E-08 | -5.144019E-12 | 6.973326E-17 | -7.330968E-21 | 7.818988E-25 | -1.099803E-29 |
| 4 | 0 | 3.878903E-09 | 7.795334E-12 | -6.781754E-16 | 5.265168E-20 | -3.124244E-24 | 7.960469E-29 |
| 5 | 0 | 8.445174E-09 | 3.143938E-11 | -2.614011E-14 | 2.098089E-17 | -1.054713E-20 | 2.300997E-24 |
| 6 | 0 | -2.863861E-09 | -5.305438E-15 | 1.71713E-18 | -3.511472E-23 | -1.813806E-28 | 5.037276E-32 |
| 7 | 0 | -3.549063E-09 | -1.408264E-13 | 1.93176E-19 | 5.091573E-23 | -4.316781E-27 | 8.877331E-32 |
| 10 | 0 | -5.841539E-09 | -2.405096E-13 | 4.28889E-18 | -7.43479E-22 | 2.311772E-26 | -5.842989E-31 |
| 12 | 0 | -5.913583E-09 | -4.340165E-14 | -1.651705E-17 | -1.294295E-22 | 1.623655E-26 | -3.143454E-30 |
| 14 | 0 | -8.534527E-08 | -8.202426E-12 | -7.411706E-16 | -1.255475E-20 | -2.566756E-24 | -3.831608E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the table leaves out the distance to the image. The calculated one is filled in. The
  whole length is 1411.8 mm with it, and the text says about 1411 mm.
- The index 1.56 of calcium fluoride (fluorite) is the one printed in the table.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an arc with image heights from 9 to 15 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.03 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
