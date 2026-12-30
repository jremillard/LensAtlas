# Lithography lens with two pierced mirrors for 157 nm, NA 0.8

- lens: US6631036B2/table-2
- source: US6631036B2
- example: Table 2, FIG. 3, in text.md
- type: lithography, mirrors and lenses
- elements: 40
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.8
- wavelength_um: 0.15763
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss. The first part has two
concave mirrors with a hole in the middle, which face each other as in a microscope objective with
mirrors. It makes an image, and a second part of lenses only focuses it on the wafer. The middle of
the beam is lost at the holes. All lenses are of calcium fluoride and many surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157.63 nm, the wavelength of the patent: CaF2 1.5584.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 26.122 from surface 1.
- Stop: surface 29.
- Numerical aperture at the object 0.2.
- Field: image heights up to 11.4.
- Image: surface 84, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -226.258 | 4 | CaF2 |  |
| 2 | sphere | 1694.91 | 7.361 | air |  |
| 3 | sphere | -210.02 | 4.023 | CaF2 |  |
| 4 | sphere | -4263.571 | 0.75 | air |  |
| 5 | sphere | 353.55 | 30.488 | CaF2 |  |
| 6 | sphere | -137.865 | 0.75 | air |  |
| 7 | sphere | 116.889 | 15.735 | CaF2 |  |
| 8 | sphere | 177.655 | 5.923 | air |  |
| 9 | sphere | 118.343 | 32.491 | CaF2 |  |
| 10 | sphere | -373.347 | 2.66 | air |  |
| 11 | even asphere | -231.515 | 7.862 | CaF2 |  |
| 12 | sphere | 88.994 | 0.864 | air |  |
| 13 | sphere | 77.637 | 8.155 | CaF2 |  |
| 14 | sphere | 81.208 | 20.608 | air |  |
| 15 | sphere | 221.89 | 9.012 | CaF2 |  |
| 16 | sphere | 163.578 | 2.429 | air |  |
| 17 | sphere | 110.213 | 27.605 | CaF2 |  |
| 18 | sphere | -1324.253 | 9.444 | air |  |
| 19 | sphere | 97.719 | 4 | CaF2 |  |
| 20 | sphere | 64.603 | 14.158 | air |  |
| 21 | even asphere | 684.267 | 5.079 | CaF2 |  |
| 22 | sphere | 216.155 | 24.074 | air |  |
| 23 | sphere | -57.188 | 2 | CaF2 |  |
| 24 | sphere | -92.747 | 5.064 | air |  |
| 25 | sphere | -72.557 | 2 | CaF2 |  |
| 26 | even asphere | 344.86 | 189.734 | air |  |
| 27 | sphere | infinity | 189.734 | air | plane of the opening |
| 28 | even asphere | -813.737 | -189.734 | mirror | concave mirror |
| 29 | sphere | infinity | -189.734 | air | stop |
| 30 | even asphere | 910.975 | 189.734 | mirror | concave mirror |
| 31 | sphere | infinity | 189.734 | air | plane of the opening |
| 32 | even asphere | -416.373 | 2 | CaF2 |  |
| 33 | sphere | 65.887 | 4.948 | air |  |
| 34 | sphere | 80.253 | 2 | CaF2 |  |
| 35 | sphere | 54.61 | 31.217 | air |  |
| 36 | sphere | -84.333 | 7.747 | CaF2 |  |
| 37 | sphere | -75.708 | 0.75 | air |  |
| 38 | sphere | -1017.773 | 27.565 | CaF2 |  |
| 39 | sphere | -155.591 | 5.282 | air |  |
| 40 | sphere | -81.31 | 8.228 | CaF2 |  |
| 41 | sphere | -68.211 | 1.949 | air |  |
| 42 | sphere | -78.791 | 6.095 | CaF2 |  |
| 43 | sphere | -108.111 | 2.6 | air |  |
| 44 | sphere | -81.487 | 21.352 | CaF2 |  |
| 45 | sphere | -143.068 | 0.938 | air |  |
| 46 | sphere | 199.62 | 40.095 | CaF2 |  |
| 47 | even asphere | -145.642 | 20 | air |  |
| 48 | sphere | infinity | 44.528 | air |  |
| 49 | sphere | -75.128 | 4.117 | CaF2 |  |
| 50 | sphere | -90.888 | 0.971 | air |  |
| 51 | sphere | -632.737 | 22.418 | CaF2 |  |
| 52 | even asphere | 408.536 | 0.9 | air |  |
| 53 | sphere | 147.577 | 23.537 | CaF2 |  |
| 54 | sphere | -284.699 | 1.148 | air |  |
| 55 | sphere | 544.076 | 28.648 | CaF2 |  |
| 56 | sphere | -917.06 | 10.169 | air |  |
| 57 | sphere | 1123.355 | 15.459 | CaF2 |  |
| 58 | sphere | 2847.866 | 22.266 | air |  |
| 59 | sphere | -84.178 | 4 | CaF2 |  |
| 60 | sphere | -351.55 | 0.75 | air |  |
| 61 | sphere | 131.866 | 26.379 | CaF2 |  |
| 62 | sphere | -235.538 | 2.325 | air |  |
| 63 | sphere | 222.992 | 31.521 | CaF2 |  |
| 64 | sphere | 38305.126 | 9.715 | air |  |
| 65 | even asphere | -2322.734 | 22.553 | CaF2 |  |
| 66 | sphere | 1104.047 | 13.909 | air |  |
| 67 | sphere | -81.868 | 7.918 | CaF2 |  |
| 68 | sphere | -177.471 | 8.961 | air |  |
| 69 | sphere | -86.806 | 6.077 | CaF2 |  |
| 70 | sphere | -96.333 | 1.537 | air |  |
| 71 | sphere | infinity | 0.75 | air |  |
| 72 | sphere | 130.184 | 4.81 | CaF2 |  |
| 73 | sphere | 97.753 | 2.761 | air |  |
| 74 | sphere | 116.56 | 23.022 | CaF2 |  |
| 75 | sphere | -270.739 | 0.75 | air |  |
| 76 | sphere | 194.68 | 18.881 | CaF2 |  |
| 77 | even asphere | -210.64 | 0.75 | air |  |
| 78 | sphere | 55.466 | 43.62 | CaF2 |  |
| 79 | sphere | 50.189 | 2.182 | air |  |
| 80 | sphere | 37.769 | 13.715 | CaF2 |  |
| 81 | sphere | 77 | 1.188 | air |  |
| 82 | sphere | 60.105 | 8.895 | CaF2 |  |
| 83 | sphere | 185.707 | 5.644 | air |  |
| 84 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.5584. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 11 | 2.3650089 | 4.7948994E-08 | 6.6041751E-12 | -7.5629783E-16 | 6.8051926E-20 | -2.6661299E-24 | 0 | 0 |
| 21 | 0 | 1.5095968E-07 | -5.1205494E-11 | -5.6104318E-15 | -1.1170202E-17 | 2.5180003E-21 | -1.6947646E-24 | 0 |
| 26 | -7.008593 | -5.923208E-08 | 1.8904598E-11 | -4.3789688E-16 | -5.2390051E-19 | 1.9122782E-22 | 0 | 0 |
| 28 | -1.0459455 | -4.4855501E-11 | -1.1765058E-16 | -1.0495271E-21 | -8.6193285E-27 | -2.2741678E-32 | 3.345014E-38 | -3.2864982E-44 |
| 30 | -0.90362752 | 6.1937791E-11 | -1.3446162E-16 | -1.5090128E-21 | -7.4219927E-27 | -4.5359699E-32 | 1.9864632E-37 | -1.4499019E-42 |
| 32 | -13.314258 | 6.0271813E-08 | 2.4503002E-11 | -4.1424984E-15 | 3.9174543E-19 | -1.088457E-26 | 0 | 0 |
| 47 | 0.43766783 | -2.5904883E-08 | 4.6969372E-13 | 7.6664691E-17 | 8.5077643E-22 | -1.1862454E-26 | 0 | 0 |
| 52 | 14.235947 | 9.7739123E-08 | -6.6275588E-12 | -2.5378613E-16 | -1.2819617E-19 | -1.1824178E-26 | 0 | 0 |
| 65 | 504.94856 | -2.6166776E-08 | -3.0634423E-11 | 3.9649847E-15 | -1.7144211E-18 | -1.1873901E-26 | 0 | 0 |
| 77 | -6.3257878 | 4.0959435E-08 | 1.7122736E-13 | 9.6394486E-16 | -2.8476044E-19 | 7.2741688E-24 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.8 |  | 0.008 | printed | text |
| image | paraxial image behind the last surface of the table |  | 5.644 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- EX in the patent works as K = -EX.
- The index of calcium fluoride is not printed. 1.5584 at 157.63 nm is used, and the table works
  best with it.
- The spaces are filled with nitrogen. It is taken as air with the index 1.
- The numbers 28 and 32 are missing in the list of surfaces. The distances fit only with two planes
  there, one in front of each mirror pass, at 189.734 mm. They are filled in.
- Aperture: the numerical aperture 0.8 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives the image diameter, 22.8 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.09 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
