# Lithography lens without mirrors for 193 nm, NA 0.93

- lens: US7154676B2/table-1
- source: US7154676B2
- example: Table 1, FIG. 1, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere, even asphere
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.93
- wavelength_um: 0.193304
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss, with a very high aperture
for a lens in air. It has 29 lenses and plates of quartz glass, and 12 surfaces are aspheric. The
beam is narrow at only one place, which keeps the lens short.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193.304 nm, the wavelength of the patent: SiO2 1.56028895. The gas between the lenses
  has an index of its own in the table: L710 0.999982, HE193 0.999712.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 33.6 from surface 1, in a medium L710.
- Stop: surface 44.
- Numerical aperture at the object 0.2325.
- Field: image heights up to 14.02.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.116348742 | L710 |  |
| 2 | 543769.142501049 | 8 | SiO2 | asphere |
| 3 | 161.642131585 | 4.159723042 | HE193 |  |
| 4 | 218.691761237 | 8.4 | SiO2 | asphere |
| 5 | 219.026045883 | 37.232327077 | HE193 |  |
| 6 | -126.273541233 | 9.059812069 | SiO2 |  |
| 7 | 590.000664984 | 5.888594676 | HE193 | asphere |
| 8 | 874.341541676 | 45.211384116 | SiO2 |  |
| 9 | -198.096216449 | 0.750325389 | HE193 |  |
| 10 | 946.84809781 | 38.538214934 | SiO2 | asphere |
| 11 | -425.263923111 | 1.158522801 | HE193 |  |
| 12 | 350.163434277 | 30.488033825 | SiO2 |  |
| 13 | 1009.701801617 | 1.197549469 | HE193 |  |
| 14 | 286.135356357 | 98.148093037 | SiO2 |  |
| 15 | 19301.42969511 | 0.7 | HE193 |  |
| 16 | 272.045958073 | 31.009665217 | SiO2 |  |
| 17 | 737.805495222 | 0.7 | HE193 |  |
| 18 | 250.056020156 | 17.94557156 | SiO2 |  |
| 19 | 331.91151431 | 0.7 | HE193 |  |
| 20 | 254.183348934 | 45.167991817 | SiO2 |  |
| 21 | 168.278221248 | 12.633486164 | HE193 |  |
| 22 | 333.410550457 | 8 | SiO2 |  |
| 23 | 305.673163674 | 33.620359548 | HE193 | asphere |
| 24 | -126.882359261 | 8.4 | SiO2 |  |
| 25 | 623.561065898 | 22.92016625 | HE193 |  |
| 26 | -159.640135295 | 21.959811493 | SiO2 |  |
| 27 | 612.121329616 | 25.136797688 | HE193 |  |
| 28 | -256.899270677 | 16.106811172 | SiO2 |  |
| 29 | -6721.059689803 | 10.198456701 | HE193 |  |
| 30 | -759.091077253 | 33.505555154 | SiO2 |  |
| 31 | -373.512212393 | 2.955259188 | HE193 | asphere |
| 32 | -482.275268598 | 42.142366706 | SiO2 |  |
| 33 | -167.944569801 | 24.912342267 | HE193 |  |
| 34 | 352.644000465 | 12.417917014 | SiO2 |  |
| 35 | 239.800147366 | 38.495163859 | HE193 |  |
| 36 | 919.430222419 | 12.380604737 | SiO2 | asphere |
| 37 | 415.408472297 | 13.298822306 | HE193 |  |
| 38 | 448.474261455 | 47.786431536 | SiO2 |  |
| 39 | -1304.870981174 | 0.7 | HE193 |  |
| 40 | 549.477937127 | 77.507833077 | SiO2 |  |
| 41 | -411.968607019 | 30.091104049 | HE193 | asphere |
| 42 | -264.05454203 | 15.75 | SiO2 |  |
| 43 | -528.210359924 | 37 | HE193 | asphere |
| 44 | infinity | -10 | HE193 | diaphragm |
| 45 | 435.061723432 | 15.75 | SiO2 | asphere |
| 46 | 280.349256994 | 17.105701219 | HE193 |  |
| 47 | 322.068458373 | 94.193714724 | SiO2 |  |
| 48 | -987.718496827 | 1.636340795 | HE193 | asphere |
| 49 | 335.441022838 | 82.947217201 | SiO2 |  |
| 50 | -1114.388548306 | 1.270418444 | HE193 | asphere |
| 51 | 160.5658306 | 40.174196562 | SiO2 |  |
| 52 | 202.910977254 | 1.342289784 | HE193 |  |
| 53 | 157.797608135 | 61.229633415 | SiO2 |  |
| 54 | 535.601426702 | 12.273585235 | HE193 |  |
| 55 | 15736.124930284 | 15.585688667 | SiO2 |  |
| 56 | 394.939976545 | 3.77608184 | HE193 |  |
| 57 | 316.842290121 | 22.015913317 | SiO2 |  |
| 58 | 7602.251381444 | 2.7 | L710 |  |
| 59 | infinity | 3.15 | SiO2 |  |
| 60 | infinity | 9 | L710 |  |

SiO2 is fused silica with the index 1.56028895. L710 is air with the index 0.999982. HE193 is helium
with the index 0.999712.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.22433248E-08 | 9.17630275E-12 | 5.91043068E-16 | -2.47816893E-19 | 3.41011256E-23 | -2.42906864E-27 | 0 |
| 4 | 0 | 2.09935818E-07 | -1.58583859E-11 | -7.02615456E-16 | 3.85802113E-19 | -7.10886225E-23 | 7.34912873E-27 | -3.35590933E-31 |
| 7 | 0 | 6.30425513E-09 | -3.91904384E-13 | -1.31611782E-17 | -2.73217947E-21 | -3.04177451E-25 | 6.68937241E-29 | -3.22999413E-33 |
| 10 | 0 | 4.51583031E-09 | 1.37702459E-13 | -6.06055882E-18 | -2.53779695E-22 | -3.73570196E-27 | 1.13076924E-30 | -3.82690442E-35 |
| 23 | 0 | 7.72459905E-08 | 3.04280743E-12 | 2.31066672E-16 | 4.78460943E-21 | 4.57773509E-24 | -5.03222417E-28 | 5.93537498E-32 |
| 31 | 0 | 1.22715232E-08 | -5.90002335E-13 | -1.03677463E-17 | 1.00008208E-22 | 1.75475591E-26 | -6.61198967E-31 | 0 |
| 36 | 0 | 3.01531517E-09 | -4.91017017E-14 | 2.75994489E-19 | 2.00585563E-23 | -1.3349529E-27 | 7.55261132E-32 | -3.14630848E-37 |
| 41 | 0 | -3.34727519E-10 | -1.54638784E-14 | -2.56886946E-19 | 2.42822109E-25 | 1.92288995E-29 | 7.09209045E-33 | 0 |
| 43 | 0 | -6.26438092E-10 | -2.42562722E-15 | -1.54495891E-19 | -1.83563042E-24 | 4.03910963E-29 | 2.69828997E-33 | -1.10606501E-37 |
| 45 | 0 | -3.73975169E-09 | -3.74336974E-15 | 9.4587296E-19 | -1.44091264E-24 | 1.88129553E-28 | 2.31885357E-33 | -7.26295145E-38 |
| 48 | 0 | -4.13086555E-10 | 3.90501705E-14 | 3.91619841E-20 | 3.2147578E-24 | 1.41056342E-28 | 7.14264851E-34 | 1.33303621E-38 |
| 50 | 0 | 8.02621332E-10 | 1.98373377E-14 | 1.35524355E-22 | -1.48469224E-24 | -1.00499822E-30 | -1.45678875E-33 | 5.08658073E-38 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.93 |  | 0.0093 | printed | text |
| image | paraxial image behind the last surface of the table |  | 9 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table does not name it. The separate plane in the wide part near the wafer is taken.
- The whole length from reticle to wafer is 1342.24 mm, as printed (1342).
- Aperture: the numerical aperture 0.93 at the image is printed. The one at the object is this times
  the magnification.
- Field: the field size of 10.5 x 26 mm is printed. This is half its diagonal.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
