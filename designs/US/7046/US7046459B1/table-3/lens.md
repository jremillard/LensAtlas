# Lithography lens with a concave mirror, 157 nm, NA 0.85, table 3

- lens: US7046459B1/table-3
- source: US7046459B1
- example: Tables 3 and 4, in text.md
- type: lithography, mirrors and lenses
- elements: 26
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.85
- wavelength_um: 0.15763
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 157 nm, by Carl Zeiss, from the patent
"Catadioptric reduction lens". Two plane mirrors send the light to a concave mirror and on to a
second part of lenses. A picture is made in between. All lenses are of calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 157.6 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 38 from surface 1.
- Stop: surface 40.
- Numerical aperture at the object 0.2125.
- Field: image heights up to 13.29.
- Image: surface 55, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | sphere | infinity | 10 | 1.55840983 |  |
| 3 | sphere | infinity | 75 | air |  |
| 4 | sphere | infinity | 0 | mirror | plane mirror |
| 5 | sphere | infinity | -30 | air |  |
| 6 | sphere | -641.30772022 | -23.416007239 | 1.55840983 |  |
| 7 | even asphere | 1000 | -250.303777031 | air |  |
| 8 | sphere | -453.3918992 | -19.343368806 | 1.55840983 |  |
| 9 | even asphere | -1053.86201232 | -236.097494268 | air |  |
| 10 | sphere | 364.590613387 | -15 | 1.55840983 |  |
| 11 | even asphere | -3544.10419273 | -41.574651954 | air |  |
| 12 | sphere | 191.741221431 | -15 | 1.55840983 |  |
| 13 | sphere | 670.394926894 | -28.663186491 | air |  |
| 14 | sphere | 249.190705946 | 28.663186491 | mirror | concave mirror |
| 15 | sphere | 670.394926894 | 15 | 1.55840983 |  |
| 16 | sphere | 191.741221431 | 41.574651954 | air |  |
| 17 | even asphere | -3544.10419273 | 15 | 1.55840983 |  |
| 18 | sphere | 364.590613387 | 236.097494268 | air |  |
| 19 | even asphere | -1053.86201232 | 19.343368806 | 1.55840983 |  |
| 20 | sphere | -453.3918992 | 228.719702096 | air |  |
| 21 | sphere | infinity | 21.584074291 | air |  |
| 22 | even asphere | 1000 | 23.416007239 | 1.55840983 |  |
| 23 | sphere | -641.30772022 | 16 | air |  |
| 24 | sphere | infinity | 0 | mirror | plane mirror |
| 25 | sphere | infinity | -115 | air |  |
| 26 | even asphere | -335.357779463 | -30.056610339 | 1.55840983 |  |
| 27 | sphere | 1510.81097094 | -219.517838323 | air |  |
| 28 | even asphere | 12324.2583136 | -15 | 1.55840983 |  |
| 29 | sphere | -447.264669445 | -26.756265976 | air |  |
| 30 | sphere | 1126.48526821 | -24.190199191 | 1.55840983 |  |
| 31 | sphere | 301.609222325 | -49.713440592 | air |  |
| 32 | even asphere | -241.897275411 | -15 | 1.55840983 |  |
| 33 | sphere | -154.971453131 | -18.567453547 | air |  |
| 34 | sphere | -217.571765793 | -25.078509644 | 1.55840983 |  |
| 35 | sphere | -490.27189357 | -16.150668927 | air |  |
| 36 | even asphere | -228.235468727 | -15 | 1.55840983 |  |
| 37 | sphere | -157.055700171 | -34.035069427 | air |  |
| 38 | sphere | -287.052154548 | -40.519579185 | 1.55840983 |  |
| 39 | sphere | 631.207895248 | -37.679553832 | air |  |
| 40 | sphere | infinity | 0.355249183 | air | stop |
| 41 | sphere | -313.083432913 | -55.043917213 | 1.55840983 |  |
| 42 | sphere | 249.42544976 | -1.3 | air |  |
| 43 | even asphere | 316.62333268 | -11.520989587 | 1.55840983 |  |
| 44 | sphere | -201.075131179 | -16.566037659 | air |  |
| 45 | sphere | -335.828208689 | -47.396334412 | 1.55840983 |  |
| 46 | sphere | 301.868735231 | -1.3 | air |  |
| 47 | sphere | -178.999700145 | -26.411511799 | 1.55840983 |  |
| 48 | sphere | -435.182342636 | -1.3 | air |  |
| 49 | sphere | -128.675749447 | -64.898491654 | 1.55840983 |  |
| 50 | sphere | -742.665306379 | -1.3 | air |  |
| 51 | even asphere | -194.434646004 | -36.855908913 | 1.55840983 |  |
| 52 | sphere | 1041.23946422 | -0.968 | air |  |
| 53 | sphere | infinity | -8.9 | 1.55840983 |  |
| 54 | sphere | infinity | -7.999827959 | air |  |
| 55 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.6 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -2.41431821E-09 | 8.72010493E-14 | 4.83922684E-18 | -4.02746054E-22 | 1.63273036E-26 |
| 9 | 0 | 2.141208E-09 | 6.3580479E-14 | 1.49738768E-17 | -6.91341248E-22 | 1.01443213E-26 |
| 11 | 0 | 1.3276001E-08 | -3.82914189E-13 | 6.57032937E-18 | 8.90502658E-23 | -1.03184938E-26 |
| 17 | 0 | 1.3276001E-08 | -3.82914189E-13 | 6.57032937E-18 | 8.90502658E-23 | -1.03184938E-26 |
| 19 | 0 | 2.141208E-09 | 6.3580479E-14 | 1.49738768E-17 | -6.91341248E-22 | 1.01443213E-26 |
| 22 | 0 | -2.41431821E-09 | 8.72010493E-14 | 4.83922684E-18 | -4.02746054E-22 | 1.63273036E-26 |
| 26 | 0 | 3.95447304E-09 | 9.09438325E-14 | 4.22511642E-18 | -2.93972619E-22 | 1.09225112E-26 |
| 28 | 0 | 8.77986844E-09 | -9.07358887E-15 | 2.2859682E-17 | -2.14520017E-21 | 4.40304031E-26 |
| 32 | 0 | -1.89598089E-09 | 3.59150394E-13 | -1.19240218E-17 | 1.76180159E-21 | 1.53735586E-26 |
| 36 | 0 | 1.93916074E-08 | -7.79037734E-13 | -4.21634732E-18 | -9.87288145E-22 | -1.16039792E-25 |
| 43 | 0 | 1.72770997E-08 | -1.19193173E-12 | 8.57533596E-17 | -3.85173452E-21 | 1.04294762E-25 |
| 51 | 0 | 1.01869239E-07 | 4.35918644E-13 | 2.40039401E-15 | -3.61654771E-19 | 1.44807179E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.85. The one at the object is
  calculated with the magnification.
- Misprint: the patent prints -64.698491654 for the thickness of surface 49. With -64.898491654 the
  magnification is exactly 0.25 and the light on the axis meets in one point. It is used.
- Field: 26 mm x 5.5 mm on the wafer. Half the diagonal is 13.29 mm.
- Field and numerical aperture: the text gives them for the first embodiment.
- Straight drawing: the patent folds the light with plane mirrors. The table is drawn straight, so
  they are plane mirror rows without the angle.
- Stop: neither text nor table marks it. Surface 40 is a plane without glass in the second part,
  where the light beam is widest, so it is taken.
- The radius of surface 47 is printed as "-178.99970O145", with the letter O for a zero.
- With this correction the path difference on the axis at NA 0.85 is 0.017 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
