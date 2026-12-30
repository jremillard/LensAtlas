# Lithography lens for 193 nm, NA 0.75, one aspheric surface

- lens: US6954316B2/table-3
- source: US6954316B2
- example: Table 3, FIG. 3, in text.md
- type: lithography, lenses
- elements: 31
- surfaces: sphere, even asphere
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.75
- wavelength_um: 0.193304
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss. The beam has three wide
and two narrow places. It has 30 lenses and a flat plate in front of the wafer, of quartz glass and
one of calcium fluoride. The one aspheric surface sits in the first narrow place.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193.304 nm, the wavelength of the patent: SiO2 1.56028895 and CaF2 1.50143563. The
  gas between the lenses has an index of its own in the table: L710 0.999982, HE193 0.999712.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 45.96957434 from surface 1, in a medium L710.
- Stop: surface 43.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 14.02.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -163.893583594 | 7 | SiO2 |  |
| 2 | 543.2768689 | 6.914746504 | HE193 |  |
| 3 | 4925.150504439 | 17.003634307 | SiO2 |  |
| 4 | -237.663812578 | 0.7 | HE193 |  |
| 5 | 1399.349047982 | 18.279497082 | SiO2 |  |
| 6 | -282.82229696 | 0.700000001 | HE193 |  |
| 7 | 485.041831962 | 19.095677657 | SiO2 |  |
| 8 | -448.790019973 | 0.7 | HE193 |  |
| 9 | 261.052873524 | 21.940801476 | SiO2 |  |
| 10 | -776.40347841 | 0.7 | HE193 |  |
| 11 | 210.308913355 | 25.735549153 | SiO2 |  |
| 12 | 99.341848189 | 22.473973608 | HE193 |  |
| 13 | infinity | 8.009409065 | SiO2 |  |
| 14 | 130.189257019 | 24.765647204 | HE193 |  |
| 15 | -236.04420076 | 7.570027862 | SiO2 |  |
| 16 | 225.745307153 | 1.721089583 | HE193 |  |
| 17 | 249.257978944 | 10 | SiO2 |  |
| 18 | 290.876194298 | 26.689502502 | HE193 |  |
| 19 | -157.850195148 | 8 | SiO2 |  |
| 20 | -343.08973 | 21.241706809 | HE193 | asphere |
| 21 | -300.686931187 | 19.035466008 | SiO2 |  |
| 22 | -166.339801171 | 1.155814165 | HE193 |  |
| 23 | 1242.960741027 | 39.709671515 | SiO2 |  |
| 24 | -217.561562194 | 0.7 | HE193 |  |
| 25 | 873.041438293 | 28.702760134 | SiO2 |  |
| 26 | -394.309651697 | 0.700000002 | HE193 |  |
| 27 | 168.490233663 | 42.038473874 | SiO2 |  |
| 28 | infinity | 13.298461584 | HE193 |  |
| 29 | 198.769354524 | 7.491654073 | SiO2 |  |
| 30 | 127.110375082 | 32.181225955 | HE193 |  |
| 31 | -412.500785204 | 6 | SiO2 |  |
| 32 | 396.017439811 | 16.248991558 | HE193 |  |
| 33 | -267.221433894 | 6 | SiO2 |  |
| 34 | 168.512314408 | 36.354622161 | HE193 |  |
| 35 | -122.758597736 | 6.049883829 | SiO2 |  |
| 36 | 766.5236441 | 27.03340106 | HE193 |  |
| 37 | -159.522 | 16.39494469 | SiO2 |  |
| 38 | -155.641 | 0.7 | HE193 |  |
| 39 | infinity | 27.995555874 | SiO2 |  |
| 40 | -266.01673868 | 0.890470375 | HE193 |  |
| 41 | infinity | 30.098513441 | SiO2 |  |
| 42 | -290.83648517 | 7.00000001 | HE193 |  |
| 43 | infinity | 0.431524267 | HE193 | diaphragm |
| 44 | 1323.425726038 | 33.775984345 | SiO2 |  |
| 45 | -354.247417821 | 0.7 | HE193 |  |
| 46 | 253.851238303 | 43.981502597 | SiO2 |  |
| 47 | -1091.287744312 | 24.113176044 | HE193 |  |
| 48 | -256.378455601 | 10.108953957 | SiO2 |  |
| 49 | 510547.419151742 | 13.749960972 | HE193 |  |
| 50 | -549.718956763 | 46.950737825 | SiO2 |  |
| 51 | -237.550046531 | 0.733009323 | HE193 |  |
| 52 | 152.354106326 | 27.736146606 | SiO2 |  |
| 53 | 340.293718782 | 0.709804301 | HE193 |  |
| 54 | 131.460836161 | 25.026141744 | SiO2 |  |
| 55 | 293.107264484 | 10.40479883 | HE193 |  |
| 56 | 1251.239137872 | 12.817811407 | SiO2 |  |
| 57 | 260.342262866 | 1.378798137 | HE193 |  |
| 58 | 130.810580199 | 34.683194416 | SiO2 |  |
| 59 | 55.085948639 | 0.7 | HE193 |  |
| 60 | 52.721068002 | 33.14044695 | CaF2 |  |
| 61 | 357.005545933 | 2.868260812 | HE193 |  |
| 62 | infinity | 3 | SiO2 |  |
| 63 | infinity | 12 | L710 |  |

SiO2 is fused silica with the index 1.56028895; CaF2 is calcium fluoride with the index 1.50143563.
L710 is air with the index 0.999982. HE193 is helium with the index 0.999712.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 20 | 10.137327 | 4.0139591E-08 | 1.1813452E-13 | 4.5259406E-17 | -2.9594696E-21 | 1.1174027E-24 | -6.2923814E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| na_image | numerical aperture at the image | axis | 0.75 |  | 0.0075 | printed | text |
| image | paraxial image behind the last surface of the table |  | 12 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table does not name it. The separate plane in the wide part near the wafer is taken,
  where the other tables have it.
- The whole length from mask to wafer is 1000 mm, as printed.
- The patent calls the aspheric surface number 20 in one line and 21 in the next. The letter A in
  the table stands at surface 20, counted from the mask as 0.
- The reduction of four follows from the table.
- Aperture: the numerical aperture 0.75 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an image field of 10.5 x 26 mm, and 28.04 mm is its diagonal. This is half
  of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
