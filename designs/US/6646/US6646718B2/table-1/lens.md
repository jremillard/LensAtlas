# Lithography lens for 157 nm, NA 0.8, table 1

- lens: US6646718B2/table-1
- source: US6646718B2
- example: Table 1, in text.md
- type: lithography, lenses
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.8
- wavelength_um: 0.15763
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 157 nm, by Carl Zeiss,
from the patent "Projection objective having adjacently mounted aspheric lens surfaces". Pairs of
aspheric surfaces face each other, which allows a high numerical aperture at a short length.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 157.6 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 32 from surface 1, in a medium 1.0000032.
- Stop: surface 40.
- Numerical aperture at the object 0.2.
- Field: image heights up to 13.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.3863 | 1.0000032 |  |
| 2 | 331.16335 | 17.9639 | 1.55840983 |  |
| 3 | -319.61606 | 1.4764 | 1.0000032 |  |
| 4 | 766.33739 | 17.1626 | 1.55840983 |  |
| 5 | -447.35707 | 0.75 | 1.0000032 |  |
| 6 | 308.08075 | 26.1678 | 1.55840983 |  |
| 7 | -256.92156 | 0.7819 | 1.0000032 | asphere |
| 8 | -199.45907 | 7 | 1.55840983 | asphere |
| 9 | 115.4599 | 26.0557 | 1.0000032 |  |
| 10 | -155.55594 | 7 | 1.55840983 |  |
| 11 | 181.53867 | 32.6854 | 1.0000032 |  |
| 12 | -105.04755 | 7.6231 | 1.55840983 |  |
| 13 | -6182.62669 | 16.7673 | 1.0000032 | asphere |
| 14 | -441.26345 | 27.098 | 1.55840983 |  |
| 15 | -151.99078 | 2.3182 | 1.0000032 |  |
| 16 | -613.72525 | 45.3724 | 1.55840983 |  |
| 17 | -150.62373 | 2.56 | 1.0000032 |  |
| 18 | 1648.39133 | 42.5384 | 1.55840983 |  |
| 19 | -255.1668 | 2.8526 | 1.0000032 |  |
| 20 | 154.43258 | 47.9152 | 1.55840983 |  |
| 21 | 1162.40083 | 0.9293 | 1.0000032 |  |
| 22 | 261.10068 | 20.3836 | 1.55840983 |  |
| 23 | 614.72638 | 0.8679 | 1.0000032 | asphere |
| 24 | 359.5755 | 7.1688 | 1.55840983 |  |
| 25 | 126.93057 | 40.7549 | 1.0000032 |  |
| 26 | -253.19076 | 7 | 1.46483148 | water |
| 27 | 132.03893 | 28.1803 | 1.0000032 |  |
| 28 | -338.99007 | 7.6119 | 1.46483148 | water |
| 29 | 222.37424 | 39.2027 | 1.0000032 |  |
| 30 | -109.89694 | 7.0957 | 1.46483148 | water |
| 31 | 705.10739 | 19.4289 | 1.0000032 |  |
| 32 | -706.15848 | 29.6771 | 1.47810153 | water |
| 33 | -180.71599 | 5.7404 | 1.0000032 |  |
| 34 | 1725.4756 | 35.9041 | 1.47810153 | water |
| 35 | -263.01716 | 0.75 | 1.0000032 |  |
| 36 | 619.82793 | 64.0446 | 1.47810153 | water |
| 37 | -197.02647 | 0.7501 | 1.0000032 |  |
| 38 | -195.86177 | 7 | 1.46483148 | water |
| 39 | -469.6201 | 0.75 | 1.0000032 |  |
| 40 | infinity | 0.7506 | 1.0000032 | stop |
| 41 | 640.89331 | 25.4585 | 1.47810153 | water |
| 42 | -1089.9379 | 0.9804 | 1.0000032 |  |
| 43 | 322.10814 | 34.1022 | 1.47810153 | water |
| 44 | -1728.50099 | 31.9282 | 1.0000032 |  |
| 45 | -234.49414 | 46.2734 | 1.55840983 |  |
| 46 | -251.23696 | 0.9747 | 1.0000032 |  |
| 47 | 171.21141 | 29.5028 | 1.47810153 | water |
| 48 | 452.30145 | 0.8871 | 1.0000032 |  |
| 49 | 126.18074 | 28.8314 | 1.47810153 | water |
| 50 | 223.89401 | 0.7968 | 1.0000032 |  |
| 51 | 132.33315 | 25.8193 | 1.47810153 | water |
| 52 | 477.74508 | 6.4573 | 1.0000032 |  |
| 53 | infinity | 59.6825 | 1.55840983 |  |
| 54 | infinity | 0.8386 | 1.0000032 |  |
| 55 | infinity | 4 | 1.55840983 |  |
| 56 | infinity | 12.00081 | 1.0000032 |  |

The number in the material column is the index at 157.6 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 7 | -0.8141 | -1.9329025E-07 | 4.1665932E-11 | -4.7788525E-15 | 3.2860579E-19 | -1.0353791E-22 | 2.3974301E-26 |
| 8 | -1.0887 | 1.5741476E-08 | 1.630995E-11 | -4.8504855E-15 | 9.4850106E-19 | -2.3791831E-22 | 3.606927E-26 |
| 13 | 4235.0115 | 1.1616012E-07 | -1.3736028E-11 | -1.7518171E-16 | 1.5691775E-19 | -1.5713527E-23 | 5.8961427E-28 |
| 23 | 0 | 1.3578256E-09 | -2.3150666E-13 | 2.1483112E-17 | -7.8449533E-22 | -4.2373268E-26 | 1.1736643E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.8. The one at the object is
  calculated with the magnification.
- Field: 8 mm x 26 mm on the wafer. Half the diagonal is 13.6 mm.
- Stop: the text puts the diaphragm in this group of lenses. The table does not mark it. Surface 40
  is the only plane there without glass, so it is taken.
- The spaces between the lenses are filled with gas (nitrogen, helium or air). The material column
  gives its index, a little above 1.
- With NA 0.8 the path difference on the axis is 0.021 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
