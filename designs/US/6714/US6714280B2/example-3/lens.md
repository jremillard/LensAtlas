# Lithography lens of two fluoride crystals for 157 nm, 5 times smaller, NA 0.845

- lens: US6714280B2/example-3
- source: US6714280B2
- example: Working example 3, Table 5, FIG. 3, in text.md
- type: lithography, lenses
- elements: 26
- surfaces: sphere, even asphere
- materials: calcium fluoride, barium fluoride, one index each
- configurations: 1
- object: finite
- magnification: -0.2
- numerical_aperture: 0.845
- wavelength_um: 0.15762
- reading: AI

## Description

A reducing lens for making chips, by Nikon. It has 26 lenses and no mirror. 5 of them are of barium
fluoride and the others of calcium fluoride. The two crystals together correct the color error, so
the laser may have a wider spectrum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 157.62 nm, the wavelength of the patent: CaF2 1.5593067 and BaF2 1.65669.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 50.2925 from surface 1.
- Stop: surface 39.
- Numerical aperture at the object 0.169.
- Field: image heights up to 11.3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 357.2634 | 26.149 | CaF2 |  |
| 2 | -297.0401 | 1 | air |  |
| 3 | 170.9503 | 36.7291 | CaF2 |  |
| 4 | 112.6670429746 | 16.5962 | air | asphere |
| 5 | -5984.0982 | 15.0578 | CaF2 |  |
| 6 | 188.4076 | 17.0132 | air |  |
| 7 | -252.9808 | 15 | CaF2 |  |
| 8 | 262.74648905 | 30.0542 | air | asphere |
| 9 | -101.9787 | 15.0008 | CaF2 |  |
| 10 | 2235.5421 | 7.2133 | air |  |
| 11 | -888.0078 | 43.9491 | CaF2 |  |
| 12 | -147.4825 | 0.8522 | air |  |
| 13 | infinity | 31.3308 | CaF2 |  |
| 14 | -393.4393 | 1 | air |  |
| 15 | 511.469 | 56.8866 | CaF2 |  |
| 16 | -479.6698 | 2.1082 | air |  |
| 17 | 260 | 52.3298 | CaF2 |  |
| 18 | -7410.4184 | 1.029 | air |  |
| 19 | 211.4801 | 45.7949 | CaF2 |  |
| 20 | 1920.5993 | 38.5835 | air |  |
| 21 | -577.1751 | 15.6991 | BaF2 |  |
| 22 | 269.2934 | 48.1373 | air |  |
| 23 | -9370.3148425787 | 15.697 | BaF2 | asphere |
| 24 | 113.0584 | 36.9886 | air |  |
| 25 | -127.5609 | 38.262 | BaF2 |  |
| 26 | 1066.9193 | 1 | air |  |
| 27 | 471.2885 | 50.4185 | CaF2 |  |
| 28 | -141.8041 | 1.3036 | air |  |
| 29 | -178.9088 | 15 | BaF2 |  |
| 30 | 306.7672863366 | 1.6457 | air | asphere |
| 31 | 351.0282 | 56.7679 | CaF2 |  |
| 32 | -193.2869 | 1 | air |  |
| 33 | -206.3651 | 15 | BaF2 |  |
| 34 | 2888.0032345636 | 7.1378 | air | asphere |
| 35 | 3325.8738 | 38.014 | CaF2 |  |
| 36 | -322.1797 | 1 | air |  |
| 37 | 504.0637 | 55.6561 | CaF2 |  |
| 38 | -423.6964 | 14.0032 | air |  |
| 39 | infinity | 14.7678 | air | stop |
| 40 | 395.14 | 66.9711 | CaF2 |  |
| 41 | -365.3907 | 5.765 | air |  |
| 42 | -315.6666 | 25.4887 | CaF2 |  |
| 43 | -875.1589 | 7.9214 | air |  |
| 44 | 465.5962 | 40 | CaF2 |  |
| 45 | 934.4138 | 0.8496 | air |  |
| 46 | 448.1143 | 40 | CaF2 |  |
| 47 | 12656.813 | 1.1935 | air |  |
| 48 | 176.8246 | 30.8124 | CaF2 |  |
| 49 | 306.0855937754 | 26.2792 | air | asphere |
| 50 | 121.3966 | 34.7595 | CaF2 |  |
| 51 | 982.8938 | 3.0966 | air |  |
| 52 | 39919.3642 | 55.7444 | CaF2 |  |
| 53 | infinity | 10.2171 | air |  |

CaF2 is calcium fluoride with the index 1.5593067; BaF2 is barium fluoride with the index 1.65669.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0 | -5.0711E-08 | -2.69841E-12 | -2.24825E-16 | 1.47901E-20 | -7.36141E-24 | 5.28193E-28 |
| 8 | 0 | -1.17125E-07 | 2.02206E-12 | -6.53846E-17 | -2.08968E-21 | 1.13E-24 | -5.82303E-29 |
| 23 | 0 | -5.8573E-09 | 2.11397E-13 | 3.79243E-18 | 3.75671E-21 | -3.64391E-25 | 1.20656E-29 |
| 30 | 0 | -9.53171E-09 | -5.91081E-13 | 3.31023E-18 | -1.51389E-23 | -1.55302E-26 | 1.56823E-31 |
| 34 | 0 | 3.09397E-08 | 1.11371E-13 | -3.2156E-18 | -2.49671E-23 | 3.23333E-27 | -4.87033E-32 |
| 49 | 0 | -2.19448E-08 | 1.00259E-12 | 8.08155E-18 | -1.03227E-21 | 7.60326E-26 | -1.0419E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.845 |  | 0.0084 | printed | text |
| image | paraxial image behind the last surface of the table |  | 10.2171 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives the index of the two materials at 157.62 nm for the first example. It is used for
  all three.
- Aperture: the numerical aperture 0.845 at the image is printed. The one at the object is this
  times the magnification.
- Field: half the printed image diameter of 22.6 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.5 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
