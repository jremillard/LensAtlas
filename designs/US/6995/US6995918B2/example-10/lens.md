# Lithography lens with two mirrors on one axis for 157 nm, 5 times smaller, NA 0.6

- lens: US6995918B2/example-10
- source: US6995918B2
- example: Example 10, Table 10, FIG. 17, in text.md
- type: lithography, mirrors and lenses
- elements: 14
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.6
- wavelength_um: 0.157
- reading: AI

## Description

A reducing lens for chip making, by Canon. Two mirrors and 12 lenses of calcium fluoride stand on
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

- Object at a distance of 50.835 from surface 1.
- Stop: surface 27.
- Numerical aperture at the object 0.12.
- Field: image heights up to 14.
- Image: surface 34, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 146.528 | 21.763 | CaF2 |  |
| 2 | even asphere | 279.1 | 29.521 | air |  |
| 3 | sphere | -775.358 | 24.514 | CaF2 |  |
| 4 | even asphere | -290.509 | 319.054 | air |  |
| 5 | even asphere | -127.746 | 15 | CaF2 |  |
| 6 | sphere | 901.597 | 15.068 | air |  |
| 7 | even asphere | -165.915 | -15.068 | mirror | concave mirror |
| 8 | sphere | 901.597 | -15 | CaF2 |  |
| 9 | even asphere | -127.746 | -319.054 | air |  |
| 10 | even asphere | -290.509 | -24.514 | CaF2 |  |
| 11 | sphere | -775.358 | -2.093 | air |  |
| 12 | even asphere | -1091.384 | 2.093 | mirror | convex mirror |
| 13 | sphere | -775.358 | 24.514 | CaF2 |  |
| 14 | even asphere | -290.509 | 366.602 | air |  |
| 15 | sphere | -729.668 | 23.975 | CaF2 |  |
| 16 | even asphere | -353.616 | 16.059 | air |  |
| 17 | sphere | 278.912 | 36.728 | CaF2 |  |
| 18 | sphere | 1301.137 | 10 | air |  |
| 19 | even asphere | 230.845 | 40.089 | CaF2 |  |
| 20 | sphere | 858.078 | 145.157 | air |  |
| 21 | sphere | -1139.792 | 10 | CaF2 |  |
| 22 | even asphere | 209.297 | 153.635 | air |  |
| 23 | even asphere | 141.077 | 10 | CaF2 |  |
| 24 | sphere | 77.386 | 30.123 | air |  |
| 25 | sphere | 291.198 | 29.071 | CaF2 |  |
| 26 | even asphere | -210.751 | 4.057 | air |  |
| 27 | sphere | infinity | 21.331 | air | stop |
| 28 | even asphere | 204.073 | 51.876 | CaF2 |  |
| 29 | sphere | -109.376 | 0.559 | air |  |
| 30 | sphere | 220.52 | 23.237 | CaF2 |  |
| 31 | even asphere | 552.592 | 4.737 | air |  |
| 32 | even asphere | 63.753 | 26.644 | CaF2 |  |
| 33 | sphere | -13602.898 | 30 | air |  |
| 34 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 8.655896E-08 | -1.231783E-12 | 1.505671E-16 | -1.994862E-20 | 2.27464E-24 | -9.987248E-29 |
| 4 | 0 | -2.107372E-08 | 5.593304E-13 | -3.486775E-17 | 4.285967E-21 | -2.059611E-25 | 2.643547E-31 |
| 5 | 0 | 1.483901E-07 | -9.64293E-12 | -1.428407E-16 | -3.220462E-19 | 6.834179E-23 | -3.369351E-27 |
| 7 | -0.1883904 | 3.49216E-08 | 2.674541E-13 | -1.521879E-17 | -4.13426E-20 | 4.884293E-24 | -2.923001E-28 |
| 9 | 0 | 1.483901E-07 | -9.64293E-12 | -1.428407E-16 | -3.220462E-19 | 6.834179E-23 | -3.369351E-27 |
| 10 | 0 | -2.107372E-08 | 5.593304E-13 | -3.486775E-17 | 4.285967E-21 | -2.059611E-25 | 2.643547E-31 |
| 12 | -3.641713 | -1.337813E-08 | 6.093453E-13 | -2.932265E-17 | 3.05697E-21 | -1.855907E-25 | 2.51689E-30 |
| 14 | 0 | -2.107372E-08 | 5.593304E-13 | -3.486775E-17 | 4.285967E-21 | -2.059611E-25 | 2.643547E-31 |
| 16 | 0 | -1.271307E-08 | 1.326186E-12 | -6.548673E-17 | 2.782947E-21 | -7.218715E-26 | 8.926086E-31 |
| 19 | 0 | -2.542101E-08 | 1.51256E-12 | -8.198475E-17 | 3.416616E-21 | -9.166937E-26 | 1.136094E-30 |
| 22 | 0 | -1.103975E-07 | 5.579457E-12 | -1.251416E-16 | -1.137648E-20 | 3.47871E-24 | -1.372775E-28 |
| 23 | 0 | -6.58406E-07 | -9.731531E-11 | -4.923089E-15 | -1.576955E-18 | 1.557766E-21 | -4.766741E-25 |
| 26 | 0 | -2.178389E-07 | -1.364187E-11 | 1.018419E-14 | -1.147459E-18 | 1.658131E-22 | 9.278455E-27 |
| 28 | 0 | -1.27424E-07 | -3.607152E-11 | 8.050135E-15 | -1.032749E-18 | 9.644428E-23 | -4.735347E-27 |
| 31 | 0 | 6.891976E-08 | 9.356366E-12 | 3.785313E-16 | 3.015742E-18 | -7.985615E-22 | 1.332556E-25 |
| 32 | 0 | -1.469212E-07 | -7.704012E-12 | -3.664705E-15 | 3.44426E-18 | -5.454904E-22 | -8.938622E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 30 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Second patent: US7092168B2 prints the same table, and each of the two texts has many misread
  digits (17 aspheric terms and 7 other numbers differ). The light passes surfaces 3 to 6 twice, so
  those numbers are even printed twice. For each number the trace shows which one is right: with the
  text of one patent alone the path difference is 40 or 245 wavelengths, with the chosen numbers
  1.7.
- Look again: 1.7 wavelengths are left, and the image and the magnification are not quite as exact
  as in the other examples. One radius or distance still has a misprint, the same in both patents.
  For example, 153.235 in place of 153.635 behind surface 22 would leave 0.1 wavelength, but a few
  other changes would do the same. So the printed number is kept.
- The index 1.56 of calcium fluoride (fluorite) is the one printed in the table.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an arc with image heights from 7.7 to 14 mm.
- Check of the table: with the full aperture the light on the axis has path differences of about 1.7
  wavelengths at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
