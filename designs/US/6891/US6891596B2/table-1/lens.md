# Immersion lithography lens for 193 nm, five times smaller, NA 1.1

- lens: US6891596B2/table-1
- source: US6891596B2
- example: First embodiment, Tables 1 and 2, FIG. 1, in text.md
- type: lithography, lenses
- elements: 25
- surfaces: sphere, even asphere
- materials: fused silica, the liquid in front of the wafer, one index each
- configurations: 1
- object: finite
- magnification: -0.2
- numerical_aperture: 1.1
- wavelength_um: 0.193304
- reading: AI

## Description

A five times reducing lens for wafer steppers and scanners, by Carl Zeiss, with a liquid between the
last lens and the wafer. So its aperture can be larger than 1. The beam has two wide places and one
narrow place, and there are no mirrors. It has 25 lenses of quartz glass; 6 surfaces are aspheric.
The liquid has an index of 1.56 and is 8.44 mm thick.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193.304 nm, the wavelength of the patent: SiO2 1.560289 and liquid 1.56. The gas
  between the lenses has an index of its own in the table: HE193 0.999712, L710 0.999982.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 21.98016 from surface 1, in a medium L710.
- Stop: surface 42.
- Numerical aperture at the object 0.22.
- Field: image heights up to 11.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.669665462 | L710 |  |
| 2 | -697.373131352 | 8.830738819 | SiO2 |  |
| 3 | 317.877790816 | 13.366856184 | HE193 |  |
| 4 | -389.517361474 | 8.018967568 | SiO2 | asphere |
| 5 | 684.978717634 | 23.693566944 | HE193 |  |
| 6 | 612.579041806 | 13.565039007 | SiO2 | asphere |
| 7 | 315.238108546 | 24.050777166 | HE193 |  |
| 8 | -636.903175512 | 64.776862854 | SiO2 |  |
| 9 | -304.036729565 | 1 | HE193 |  |
| 10 | -942.407223581 | 39.153776761 | SiO2 |  |
| 11 | -317.623154272 | 1.332033169 | HE193 |  |
| 12 | -856.57936071 | 53.698176363 | SiO2 |  |
| 13 | -222.120764338 | 1 | HE193 |  |
| 14 | -365.979641333 | 16.565547178 | SiO2 |  |
| 15 | -300.375347712 | 1 | HE193 |  |
| 16 | 622.47247031 | 44.791302453 | SiO2 |  |
| 17 | -556.306013695 | 1.020913522 | HE193 |  |
| 18 | 135.290972565 | 40.672419816 | SiO2 |  |
| 19 | 140.238400611 | 1.007703555 | HE193 |  |
| 20 | 128.146489274 | 33.60583032 | SiO2 |  |
| 21 | 178.381821741 | 21.367336106 | HE193 |  |
| 22 | 764.2106263 | 8.040530767 | SiO2 |  |
| 23 | 81.619567541 | 55.111180427 | HE193 |  |
| 24 | -324.577506735 | 8.010204876 | SiO2 |  |
| 25 | 133.065440504 | 29.116630876 | HE193 | asphere |
| 26 | -275.984572757 | 12.121405585 | SiO2 |  |
| 27 | 2685.503343355 | 41.84307362 | HE193 |  |
| 28 | -83.024363434 | 9.31666293 | SiO2 |  |
| 29 | -271.500870518 | 7.12287902 | HE193 | asphere |
| 30 | -234.08261682 | 34.813633391 | SiO2 |  |
| 31 | -128.697921398 | 1.375380851 | HE193 |  |
| 32 | -371.070689222 | 40.964768288 | SiO2 |  |
| 33 | -158.555144143 | 2.142646331 | HE193 |  |
| 34 | 844.565103125 | 42.656894678 | SiO2 | asphere |
| 35 | -293.770426726 | 28.164927093 | HE193 |  |
| 36 | -170.081620687 | 40.27702863 | SiO2 |  |
| 37 | -316.315520485 | 10.963607028 | HE193 |  |
| 38 | 623.625571533 | 56.758798505 | SiO2 |  |
| 39 | -379.372716473 | 20.156323351 | HE193 |  |
| 40 | -246.931005408 | 18.567257168 | SiO2 |  |
| 41 | -460.148730828 | 16.465394474 | HE193 |  |
| 42 | infinity | -15.465394474 | HE193 | diaphragm |
| 43 | 506.946830874 | 18.875460558 | SiO2 |  |
| 44 | 1011.956468931 | 22.938981004 | HE193 | asphere |
| 45 | 1760.701259607 | 42.739861927 | SiO2 |  |
| 46 | -371.926449461 | 1.361397277 | HE193 |  |
| 47 | 194.244261542 | 42.532993341 | SiO2 |  |
| 48 | 689.962205932 | 1.126753967 | HE193 |  |
| 49 | 109.590774593 | 34.378356865 | SiO2 |  |
| 50 | 156.82377554 | 1.072372528 | HE193 |  |
| 51 | 118.692607648 | 80 | SiO2 |  |
| 52 | infinity | 8.436241391 | liquid | immersion liquid, to the wafer |

SiO2 is fused silica with the index 1.560289; liquid is the liquid in front of the wafer with the
index 1.56. HE193 is helium with the index 0.999712. L710 is air with the index 0.999982.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 2.13047921E-07 | -3.57933301E-11 | 2.93263063E-15 | -4.61461071E-19 | 2.7686157E-23 | 1.6274083E-27 | -3.43732853E-31 |
| 6 | 0 | -1.14265623E-07 | 2.02166625E-11 | -1.76403105E-15 | 2.3630534E-19 | -2.55314839E-23 | 1.35459868E-27 | -2.70730236E-32 |
| 25 | 0 | -9.78914413E-08 | -4.33168283E-12 | -8.01001563E-17 | -1.31611936E-19 | 6.54375176E-23 | -1.37293557E-26 | 1.58764578E-30 |
| 29 | 0 | 2.99497807E-08 | -3.16131943E-12 | -9.61008384E-17 | 2.05647555E-20 | -2.56167018E-24 | 1.74321022E-28 | -7.59802684E-33 |
| 34 | 0 | -5.83593306E-09 | -4.08253893E-15 | -3.40922951E-18 | 1.36466433E-22 | -1.03090955E-26 | 4.02018916E-31 | -9.89543799E-36 |
| 44 | 0 | -5.1891004E-09 | 3.51025484E-13 | -5.47716488E-18 | 4.43561455E-23 | 3.42844064E-28 | -1.97724021E-32 | 2.22456117E-37 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| na_image | numerical aperture at the image | axis | 1.1 |  | 0.011 | printed | text |
| image | paraxial image behind the last surface of the table |  | 8.436241391 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table does not name it. The text puts the aperture between the fourth and the fifth
  group, where the table has a separate plane.
- The surface numbers are those of the patent, which counts the mask as 0. Surface 1 is a plane in
  front of the first lens.
- Correction: the radius of surface 46 is printed as -171.926449461; -371.926449461 is used. The
  thickness behind surface 51 is printed as 60; 80 is used. With both, reduction, image and the
  printed length of 1162 mm follow.
- Correction: the radius of surface 31 is printed with one digit too few (-128.67921398).
  -128.697921398 is used. Of all digits in all places this one gives the best image: the path
  difference on the axis falls from 0.7 to 0.2 waves, and rays from the middle to the edge of the
  picture meet within 0.24 micrometers (rms) instead of 0.67.
- The gas between the lenses is not named in this table. Air at 950 mbar in front and helium between
  the lenses are taken, as in the next table.
- Aperture: the numerical aperture 1.1 at the image is printed. The one at the object is this times
  the magnification.
- Field: the printed half diameter at the wafer; the text gives an image size of 22 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.2 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
