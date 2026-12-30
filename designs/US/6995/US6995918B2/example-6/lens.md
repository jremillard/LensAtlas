# Lithography lens with two mirrors on one axis for 157 nm, 5 times smaller, NA 0.6

- lens: US6995918B2/example-6
- source: US6995918B2
- example: Example 6, Table 6, FIG. 13, in text.md
- type: lithography, mirrors and lenses
- elements: 12
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.6
- wavelength_um: 0.157
- reading: AI

## Description

A reducing lens for chip making, by Canon. Two mirrors and 10 lenses of calcium fluoride stand on
one straight axis. The field is an arc beside the axis, so the light passes beside the first mirror,
and no beam splitter is needed. An image is made on the way and focused on the wafer by the last
group of lenses.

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
- Field: image heights up to 14.4.
- Image: surface 24, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 182.669 | 30.734 | CaF2 |  |
| 2 | even asphere | -503.082 | 207.487 | air |  |
| 3 | even asphere | -210.424 | -187.803 | mirror | concave mirror |
| 4 | even asphere | 659.854 | 198.194 | mirror | concave mirror |
| 5 | even asphere | 444.311 | 36.819 | CaF2 |  |
| 6 | sphere | -268.965 | 10 | air |  |
| 7 | sphere | 453.477 | 20.965 | CaF2 |  |
| 8 | even asphere | -50557.268 | 242.048 | air |  |
| 9 | sphere | 40075.824 | 10 | CaF2 |  |
| 10 | even asphere | 139.483 | 106.449 | air |  |
| 11 | sphere | -315.12 | 10 | CaF2 |  |
| 12 | even asphere | -568.73 | 9.619 | air |  |
| 13 | sphere | infinity | 12.608 | air | stop |
| 14 | sphere | 594.545 | 31.653 | CaF2 |  |
| 15 | even asphere | -138.456 | 36.327 | air |  |
| 16 | even asphere | 237.603 | 34.661 | CaF2 |  |
| 17 | sphere | -150.971 | 0.1 | air |  |
| 18 | even asphere | 86.895 | 17.884 | CaF2 |  |
| 19 | sphere | 114.792 | 5.157 | air |  |
| 20 | sphere | 161.292 | 10 | CaF2 |  |
| 21 | even asphere | 48.459 | 2.549 | air |  |
| 22 | even asphere | 50.928 | 29.428 | CaF2 |  |
| 23 | sphere | -7294.344 | 31 | air |  |
| 24 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.099767E-08 | 9.783077E-13 | -1.844192E-16 | 3.604034E-20 | -4.028724E-24 | 1.81382E-28 |
| 3 | 5 | 5.501181E-07 | 1.471305E-10 | 2.886973E-14 | -5.770432E-17 | 2.143537E-20 | -3.24009E-24 |
| 4 | -4 | -9.10811E-09 | -4.29951E-13 | -1.602876E-17 | 3.30971E-21 | -7.11589E-25 | 4.509207E-29 |
| 5 | 0 | -2.136611E-08 | 4.694331E-13 | 1.022387E-17 | -1.167939E-21 | 3.965841E-26 | -6.232492E-31 |
| 8 | 0 | -9.037445E-09 | 3.670281E-13 | 2.497754E-17 | -1.935627E-21 | 9.346277E-26 | -2.137993E-30 |
| 10 | 0 | 1.834298E-07 | -9.750539E-12 | -4.421365E-15 | -1.558851E-18 | -7.137854E-23 | -1.911788E-26 |
| 12 | 0 | 9.777784E-08 | -1.87338E-12 | -2.797369E-15 | 9.646417E-19 | -2.470578E-22 | 3.056952E-26 |
| 15 | 0 | 8.427543E-11 | 1.174046E-11 | 5.170272E-16 | -9.544492E-20 | 3.689421E-23 | -4.096568E-27 |
| 16 | 0 | 3.081549E-08 | -1.715163E-11 | -1.340386E-15 | 4.768602E-19 | -4.768922E-23 | 1.934145E-27 |
| 18 | 0 | -2.081579E-07 | -2.247876E-11 | 7.527512E-15 | 2.070479E-18 | -5.194783E-22 | 1.217812E-25 |
| 21 | 0 | 2.662651E-07 | -3.356811E-10 | -5.994494E-14 | 9.695043E-17 | -1.088463E-19 | 3.144081E-23 |
| 22 | 0 | 3.826198E-07 | -2.597161E-10 | -5.670062E-14 | 7.056558E-17 | -9.170412E-20 | 2.592177E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 31 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Second patent: US7092168B2 prints the same table, and each of the two texts has a few misread
  digits. The term F of surface 10 is -1.911788e-026 there and e-025 here, and the term D of surface
  12 is 9.646417e-019 there and 9.645417e-019 here. The first ones are taken.
- Correction: the term E of surface 15 is printed as 3.589421e-023. With 3.689421e-023 the path
  difference falls from 4.3 to 0.02 wavelength, so this is taken.
- The index 1.56 of calcium fluoride (fluorite) is the one printed in the table.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an arc with image heights from 7.2 to 14.4 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.02 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
