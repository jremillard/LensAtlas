# Lithography lens with two concave mirrors, 193 nm, NA 0.95, table 7

- lens: US6995930B2/table-7
- source: US6995930B2
- example: Tables 7 and 8, in text.md
- type: lithography, mirrors and lenses
- elements: 33
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.95
- wavelength_um: 0.1933
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by Carl Zeiss, from the patent
"Catadioptric projection objective with geometric beam splitting". The space before the wafer is
filled with gas. All lenses are of quartz.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 193.3 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 40 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.2375.
- Field: not given in the text.
- Image: surface 68, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | sphere | 169.031176 | 30.007246 | 1.56029525 |  |
| 3 | even asphere | 172.807988 | 86.884665 | air |  |
| 4 | sphere | 262.433301 | 42.053156 | 1.56029525 |  |
| 5 | sphere | -396.930898 | 170.685368 | air |  |
| 6 | sphere | 91.344099 | 19.740243 | 1.56029525 |  |
| 7 | sphere | 105.469868 | 16.142176 | air |  |
| 8 | sphere | 137.822248 | 20.121802 | 1.56029525 |  |
| 9 | even asphere | 591.277033 | 20.282197 | air |  |
| 10 | sphere | infinity | 102.718997 | air | stop |
| 11 | even asphere | 344.588322 | 32.632993 | 1.56029525 |  |
| 12 | sphere | -119.973712 | 98.38645 | air |  |
| 13 | sphere | infinity | 10.002615 | air |  |
| 14 | sphere | infinity | -100.00119 | mirror | plane mirror |
| 15 | sphere | -248.418133 | -48.786808 | 1.56029525 |  |
| 16 | even asphere | 260.257319 | -174.240023 | air |  |
| 17 | sphere | 751.662806 | -15 | 1.56029525 |  |
| 18 | sphere | -546.358993 | -49.118038 | air |  |
| 19 | sphere | 142.99093 | -15 | 1.56029525 |  |
| 20 | even asphere | 1260.283293 | -34.59238 | air |  |
| 21 | sphere | 192.84594 | 34.59238 | mirror | concave mirror |
| 22 | even asphere | 1260.283293 | 15 | 1.56029525 |  |
| 23 | sphere | 142.99093 | 49.118038 | air |  |
| 24 | sphere | -546.358993 | 15 | 1.56029525 |  |
| 25 | sphere | 751.662806 | 174.240023 | air |  |
| 26 | even asphere | 260.257319 | 48.786808 | 1.56029525 |  |
| 27 | sphere | -248.418133 | 99.99923 | air |  |
| 28 | sphere | infinity | 95.0159 | air |  |
| 29 | sphere | 177.681287 | 30.008789 | 1.56029525 |  |
| 30 | even asphere | -516.705121 | 171.287965 | air |  |
| 31 | sphere | 217.8178 | 29.576821 | 1.56029525 |  |
| 32 | sphere | 310.498099 | 41.61856 | air |  |
| 33 | sphere | -166.352653 | 15 | 1.56029525 |  |
| 34 | even asphere | 439.160019 | 39.859648 | air |  |
| 35 | sphere | -192.193047 | -39.859648 | mirror | concave mirror |
| 36 | even asphere | 439.160019 | -15 | 1.56029525 |  |
| 37 | sphere | -166.352653 | -41.61856 | air |  |
| 38 | sphere | 310.498099 | -29.576821 | 1.56029525 |  |
| 39 | sphere | 217.8178 | -171.287965 | air |  |
| 40 | even asphere | -516.705121 | -30.008789 | 1.56029525 |  |
| 41 | sphere | 177.681287 | -60.011782 | air |  |
| 42 | sphere | infinity | -9.997777 | air |  |
| 43 | sphere | infinity | 90.957117 | mirror | plane mirror |
| 44 | sphere | 144.598375 | 33.191986 | 1.56029525 |  |
| 45 | sphere | -312.576397 | 52.726003 | air |  |
| 46 | sphere | -107.38998 | 9.492973 | 1.56029525 |  |
| 47 | sphere | 165.65829 | 32.869123 | air |  |
| 48 | even asphere | -577.192238 | 25.782062 | 1.56029525 |  |
| 49 | sphere | -150.951285 | 0.976825 | air |  |
| 50 | sphere | 29506.35748 | 24.339009 | 1.56029525 |  |
| 51 | sphere | -374.391026 | 0.956935 | air |  |
| 52 | even asphere | 644.947215 | 57.187603 | 1.56029525 |  |
| 53 | sphere | -174.623921 | 16.895926 | air |  |
| 54 | sphere | 1344.546605 | 39.235791 | 1.56029525 |  |
| 55 | sphere | -218.318622 | 12.126286 | air |  |
| 56 | sphere | -165.249581 | 9.493815 | 1.56029525 |  |
| 57 | sphere | -529.158535 | 0.942157 | air |  |
| 58 | sphere | 199.277639 | 44.383379 | 1.56029525 |  |
| 59 | sphere | -1049.4915 | 7.470338 | air |  |
| 60 | sphere | 208.537801 | 18.754883 | 1.56029525 |  |
| 61 | sphere | 334.304631 | 5.703329 | air |  |
| 62 | sphere | 83.732122 | 29.89533 | 1.56029525 |  |
| 63 | even asphere | 175.404465 | 0.950929 | air |  |
| 64 | sphere | 81.491876 | 26.728679 | 1.56029525 |  |
| 65 | sphere | 443.279667 | 3.284129 | air |  |
| 66 | sphere | infinity | 10 | 1.56029525 |  |
| 67 | sphere | infinity | 6 | air |  |
| 68 | sphere | infinity |  |  | image |

The number in the material column is the index at 193.3 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 3.188825E-08 | 2.650655E-13 | -6.675542E-17 | 2.771063E-20 | -3.914426E-24 | 2.025798E-28 |
| 9 | 0 | 5.249301E-08 | 9.672904E-12 | 5.067159E-15 | -2.297083E-19 | 4.468892E-23 | 6.699558E-27 |
| 11 | 0 | -1.52348E-07 | 6.099552E-12 | -1.44243E-16 | -4.973879E-20 | 1.037858E-23 | -7.916827E-28 |
| 16 | 0 | -2.416867E-08 | -5.962244E-13 | 1.303177E-17 | 4.998372E-22 | 2.854081E-26 | -4.246522E-30 |
| 20 | 0 | 2.294396E-08 | -1.007737E-12 | 5.222514E-17 | -4.373272E-21 | 2.022375E-25 | -5.622426E-30 |
| 22 | 0 | 2.294396E-08 | -1.007737E-12 | 5.222514E-17 | -4.373272E-21 | 2.022375E-25 | -5.622426E-30 |
| 26 | 0 | -2.416867E-08 | -5.962244E-13 | 1.303177E-17 | 4.998372E-22 | 2.854081E-26 | -4.246522E-30 |
| 30 | 0 | 7.462841E-08 | -1.480049E-12 | 7.038597E-18 | -6.746798E-21 | 1.842201E-24 | -1.185318E-28 |
| 34 | 0 | -6.2153E-08 | 3.990211E-12 | -2.682924E-16 | 1.575407E-20 | -6.565311E-25 | 1.800037E-29 |
| 36 | 0 | -6.2153E-08 | 3.990211E-12 | -2.682924E-16 | 1.575407E-20 | -6.565311E-25 | 1.800037E-29 |
| 40 | 0 | 7.462841E-08 | -1.480049E-12 | 7.038597E-18 | -6.746798E-21 | 1.842201E-24 | -1.185318E-28 |
| 48 | 0 | -1.26317E-07 | 1.704645E-12 | -1.072376E-16 | 1.095795E-19 | -9.786894E-24 | 8.828862E-28 |
| 52 | 0 | -3.644419E-08 | 2.830363E-12 | -6.930387E-17 | -7.69728E-21 | 7.864096E-25 | -2.506008E-29 |
| 63 | 0 | 1.07346E-07 | 3.012743E-11 | -1.142275E-15 | 2.057679E-19 | 1.754484E-23 | 3.45073E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.95. The one at the object is
  calculated with the magnification.
- Misprint: the patent prints "--" for the radius of surface 59 and -1.142275E-16 for C3 of surface
  63. The radius -1049.4915 is calculated from the printed image distance of 6; the magnification is
  then 0.25000, as printed. C3 must be -1.142275E-15.
- Straight drawing: the patent folds the light with plane mirrors. The table is drawn straight, so
  they are plane mirror rows without the angle.
- Stop: the text does not tell it for this embodiment. In the similar one of table 5 it is in the
  first part of lenses. Surface 10 is the plane without glass there.
- With this correction the path difference on the axis at NA 0.95 is 0.047 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
