# Immersion lithography lens for 193 nm, five times smaller, NA 1.1

- lens: US6891596B2/table-3
- source: US6891596B2
- example: Second embodiment, Tables 3 and 4, FIG. 2, in text.md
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
narrow place, and there are no mirrors. It has 25 lenses of quartz glass; 9 surfaces are aspheric.
The liquid has an index of 1.37 and is 10.4 mm thick.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193.304 nm, the wavelength of the patent: SiO2 1.560289 and liquid 1.37. The gas
  between the lenses has an index of its own in the table: HE193 0.999712, L710 0.999982.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 21.96016 from surface 1, in a medium L710.
- Stop: surface 44.
- Numerical aperture at the object 0.22.
- Field: image heights up to 11.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6.228362492 | L710 |  |
| 2 | -603.070624671 | 9.913063455 | SiO2 |  |
| 3 | 280.916333783 | 13.300217883 | HE193 |  |
| 4 | -461.660931347 | 8 | SiO2 | asphere |
| 5 | 681.261406487 | 25.180533824 | HE193 |  |
| 6 | 421.796712825 | 13.410028997 | SiO2 | asphere |
| 7 | 306.236502978 | 23.641854301 | HE193 |  |
| 8 | -881.74305988 | 64.144962259 | SiO2 |  |
| 9 | -397.616228767 | 1.03271583 | HE193 |  |
| 10 | -1049.99526697 | 39.473283137 | SiO2 |  |
| 11 | -286.549348161 | 2.251083978 | HE193 |  |
| 12 | -659.27368477 | 52.089256568 | SiO2 |  |
| 13 | -209.207390137 | 1.008491553 | HE193 |  |
| 14 | -565.795559961 | 15.829681399 | SiO2 |  |
| 15 | -410.848668817 | 1.000000613 | HE193 |  |
| 16 | 809.207497255 | 37.599045382 | SiO2 |  |
| 17 | -599.260287529 | 1.00000015 | HE193 | asphere |
| 18 | 136.304287826 | 42.5283852 | SiO2 |  |
| 19 | 157.516637917 | 1 | HE193 |  |
| 20 | 126.013978931 | 34.051407776 | SiO2 |  |
| 21 | 157.519818688 | 23.594259229 | HE193 |  |
| 22 | 795.455608357 | 9.039828932 | SiO2 |  |
| 23 | 78.918295718 | 38.235934318 | HE193 |  |
| 24 | -647.136797738 | 8.000000184 | SiO2 |  |
| 25 | 148.158813477 | 32.440106724 | HE193 | asphere |
| 26 | -187.858636028 | 9.960377452 | SiO2 |  |
| 27 | 1367.4487041 | 41.007582498 | HE193 |  |
| 28 | -87.255013445 | 8.475217865 | SiO2 |  |
| 29 | -396.760639119 | 6.4736819 | HE193 | asphere |
| 30 | -317.095597644 | 34.300021646 | SiO2 |  |
| 31 | -136.816156215 | 1.956487291 | HE193 |  |
| 32 | -384.621022314 | 38.250859127 | SiO2 |  |
| 33 | -158.063116797 | 1.000000006 | HE193 |  |
| 34 | 807.690134078 | 41.456271568 | SiO2 | asphere |
| 35 | -280.885163902 | 25.354581091 | HE193 |  |
| 36 | -166.502630134 | 9.238823967 | SiO2 |  |
| 37 | 988.468038668 | 6.683211723 | HE193 |  |
| 38 | 1106.58320037 | 44.055972378 | SiO2 |  |
| 39 | -353.437766566 | 1.000000005 | HE193 |  |
| 40 | 445.824457242 | 52.624318854 | SiO2 |  |
| 41 | -460.556866224 | 26.18880988 | HE193 | asphere |
| 42 | -248.318425801 | 36.70647218 | SiO2 |  |
| 43 | -340.049722714 | 16.332593082 | HE193 | asphere |
| 44 | infinity | 12.926710616 | HE193 | diaphragm |
| 45 | 1026.96390566 | 42.807368082 | SiO2 |  |
| 46 | -417.465602619 | 1.875432853 | HE193 |  |
| 47 | 189.031074062 | 41.889218814 | SiO2 |  |
| 48 | 698.09590458 | 1.076370948 | HE193 | asphere |
| 49 | 109.988479121 | 34.053123871 | SiO2 |  |
| 50 | 167.347263939 | 1.034746212 | HE193 |  |
| 51 | 123.915863411 | 79.999373259 | SiO2 |  |
| 52 | infinity | 10.366030727 | liquid | immersion liquid, to the wafer |

SiO2 is fused silica with the index 1.560289; liquid is the liquid in front of the wafer with the
index 1.37. HE193 is helium with the index 0.999712. L710 is air with the index 0.999982.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 2.26522214E-07 | -3.59236651E-11 | 2.92133725E-15 | -3.77696824E-19 | 7.96388858E-24 | 3.91988385E-27 | -4.54711324E-31 |
| 6 | 0 | -1.19063117E-07 | 1.94138266E-11 | -1.81962009E-15 | 2.25193097E-19 | -2.25566558E-23 | 1.19237134E-27 | -2.51584924E-32 |
| 17 | 0 | 1.74375723E-11 | -2.04139734E-14 | 7.67666306E-19 | -1.93715606E-23 | 1.92834024E-27 | -7.02565837E-32 | 1.14576119E-36 |
| 25 | 0 | -6.99705361E-08 | -3.25537639E-12 | -2.93013408E-16 | -9.47751598E-20 | 4.34261555E-23 | -1.01901896E-26 | 1.42841266E-30 |
| 29 | 0 | 3.01668174E-08 | -4.16186211E-12 | -2.10017649E-17 | 1.39690646E-20 | -1.51163159E-24 | 6.56920089E-29 | -3.1541427E-33 |
| 34 | 0 | -4.23631017E-09 | -3.29710303E-14 | -3.52756803E-18 | -4.1326612E-23 | -2.1865388E-27 | 2.27691141E-31 | -8.70596013E-36 |
| 41 | 0 | 3.45855942E-09 | 5.47566277E-14 | -3.8561077E-18 | 2.74041138E-23 | 1.86632362E-27 | -3.44742394E-32 | 3.29571792E-38 |
| 43 | 0 | -3.55873802E-10 | 9.63322458E-14 | -7.64415866E-19 | 2.00153471E-23 | -1.98329358E-27 | 5.52524526E-32 | -4.80876507E-37 |
| 48 | 0 | -2.25289484E-09 | 2.62711822E-13 | 3.12883195E-18 | -2.96009757E-22 | 1.93969203E-26 | -7.02702044E-31 | 1.40339412E-35 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| na_image | numerical aperture at the image | axis | 1.1 |  | 0.011 | printed | text |
| image | paraxial image behind the last surface of the table |  | 10.366030727 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: for surface 25 the constant C4 is printed as -9.17751598e-20. -9.47751598e-20 is used.
  Rays from the middle to the edge of the picture then meet within 0.2 micrometers (rms) instead of
  1.0. Of all changes of one digit in the table this one is the best.
- Stop: the table does not name it. The text puts the aperture between the fourth and the fifth
  group, where the table has a separate plane.
- The surface numbers are those of the patent, which counts the mask as 0. Surface 1 is a plane in
  front of the first lens.
- Correction: the distance behind surface 9 is printed as 1.632715830; 1.032715830 is used, because
  from there on the printed half diameters fit only this value. The distance behind surface 47 is
  printed as 41.089218814; with 41.889218814 reduction, image and path difference all become right.
- Correction: for surface 29 the constant C2 is printed twice. The second one, -2.10017649e-17, is
  C3.
- The index behind surface 49 is misread as 3.560289. It is the one of quartz glass.
- The text gives 1.37 as the index of a liquid at 157 nm, but this table uses it at 193 nm.
- The numerical aperture is not printed for this table. The printed half diameters at the last lens
  surface and at the wafer fit 1.1, the value of the first embodiment.
- Aperture: the numerical aperture 1.1 at the image is the one of the patent. The one at the object
  is this times the magnification.
- Field: the printed half diameter at the wafer; the text gives an image size of 22 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
