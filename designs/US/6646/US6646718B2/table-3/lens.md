# Lithography lens for 248 nm, NA 0.9, table 3

- lens: US6646718B2/table-3
- source: US6646718B2
- example: Table 3, in text.md
- type: lithography, lenses
- elements: 28
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.9
- wavelength_um: 0.24838
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 248 nm, by Carl Zeiss,
from the patent "Projection objective having adjacently mounted aspheric lens surfaces". Pairs of
aspheric surfaces face each other, which allows a high numerical aperture at a short length.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 32 from surface 1.
- Stop: surface 40.
- Numerical aperture at the object 0.225.
- Field: image heights up to 13.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.75 | air |  |
| 2 | 12444.588054076 | 17.524945114 | 1.50837298 |  |
| 3 | -167.739069307 | 0.765384867 | 0.999982 |  |
| 4 | 1202.845295516 | 8.943027554 | 1.50837298 |  |
| 5 | -1004.036633539 | 0.75767617 | 0.999982 |  |
| 6 | 235.86559178 | 9.298971429 | 1.50837298 |  |
| 7 | 231.56868662 | 24.888929767 | 0.999982 |  |
| 8 | -148.910928631 | 11.30796835 | 1.50837298 |  |
| 9 | -106.056725042 | 11.53105724 | 0.999982 | asphere |
| 10 | -135.467082619 | 7 | 1.50837298 | asphere |
| 11 | 236.063635384 | 11.820516442 | 0.999982 |  |
| 12 | -1613.154189634 | 7 | 1.50837298 |  |
| 13 | 222.732790977 | 38.103480975 | 0.999982 |  |
| 14 | -93.477889742 | 7.004909948 | 1.50837298 |  |
| 15 | 10625258.126273967 | 25.18332468 | 0.999982 | asphere |
| 16 | -313.395232213 | 37.921288357 | 1.50837298 |  |
| 17 | -140.728421777 | 2.422311655 | 0.999982 |  |
| 18 | -882.714069478 | 62.983288381 | 1.50837298 |  |
| 19 | -162.454752849 | 0.75 | 0.999982 |  |
| 20 | 372.954030958 | 61.56632891 | 1.50837298 |  |
| 21 | -446.221051696 | 0.75 | 0.999982 |  |
| 22 | 159.626550846 | 68.423222152 | 1.50837298 |  |
| 23 | 6881.817080351 | 0.754846049 | 0.999982 | asphere |
| 24 | 1035.238560782 | 11.490813397 | 1.50837298 |  |
| 25 | 181.49162742 | 22.00889736 | 0.999982 |  |
| 26 | 508.638145894 | 7.024491847 | 1.50837298 |  |
| 27 | 144.727315074 | 42.480962349 | 0.999982 |  |
| 28 | -315.769132147 | 7 | 1.50837298 |  |
| 29 | 168.042488686 | 60.840114041 | 0.999982 | asphere |
| 30 | -110.641058959 | 7 | 1.50837298 |  |
| 31 | 460.993264759 | 26.383956624 | 0.999982 |  |
| 32 | -573.887503383 | 33.664255268 | 1.50837298 |  |
| 33 | -189.203245467 | 0.75 | 0.999982 |  |
| 34 | -4374.531790288 | 33.200388364 | 1.50837298 |  |
| 35 | -365.840916872 | 0.75 | 0.999982 |  |
| 36 | 5367.437754044 | 32.00102033 | 1.50837298 |  |
| 37 | -556.194479444 | 0.857496674 | 0.999982 |  |
| 38 | 1425.923295786 | 68.54075199 | 1.50837298 |  |
| 39 | -318.608860176 | 8.28060273 | 0.999982 |  |
| 40 | infinity | -3.25 | 0.999982 | stop |
| 41 | 524.088279104 | 18 | 1.50837298 |  |
| 42 | 896.10774653 | 0.75 | 0.999982 |  |
| 43 | 447.468508944 | 50.493798307 | 1.50837298 |  |
| 44 | -849.886554129 | 37.700767601 | 0.999982 |  |
| 45 | -277.23272244 | 15 | 1.50837298 |  |
| 46 | -359.067701243 | 13.800352685 | 0.999982 | asphere |
| 47 | -283.705002828 | 20.143173981 | 1.50837298 | asphere |
| 48 | -264.29340916 | 0.75 | 0.999982 |  |
| 49 | 182.924856302 | 28.086938401 | 1.50837298 |  |
| 50 | 293.542915952 | 0.75 | 0.999982 |  |
| 51 | 138.051507251 | 29.667601165 | 1.50837298 |  |
| 52 | 206.495592035 | 4.518697859 | 0.999982 |  |
| 53 | 137.608373914 | 37.703252491 | 1.50837298 |  |
| 54 | 2008.206929102 | 6.2306151 | 0.999982 | asphere |
| 55 | 79833.713358573 | 27.734587521 | 1.50837298 |  |
| 56 | infinity | 5 | 0.999982 |  |
| 57 | infinity | 25 | 1.50837298 |  |
| 58 | infinity | 10 | 0.999982 |  |

The number in the material column is the index at 248.4 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 9 | -1.5058 | -1.86740544E-07 | 3.71500406E-11 | -8.38153156E-15 | 1.06034402E-18 | -7.88993246E-23 | 2.81358334E-27 |
| 10 | -1.3497 | 9.5920071E-08 | 3.31187872E-11 | -1.0227006E-14 | 1.4504888E-18 | -1.18276835E-22 | 5.49446108E-27 |
| 15 | -2.3427671857767355e+28 | 1.13856265E-07 | -9.18910043E-12 | -2.09482944E-16 | 8.75414269E-20 | -6.71659158E-24 | 1.94896163E-28 |
| 23 | 0 | 1.36987424E-08 | -6.69820602E-13 | 2.24912373E-17 | -5.16548278E-22 | 4.05832389E-27 | 3.25008659E-32 |
| 29 | 0 | -3.81602557E-09 | -1.32998252E-12 | 0 | -3.24422613E-21 | 3.55600124E-25 | -2.1113079E-29 |
| 46 | 0 | 2.20018047E-11 | -6.06720907E-16 | -1.85544385E-19 | 1.99332533E-23 | -1.25615823E-28 | 5.72017494E-33 |
| 47 | 0 | 2.59747415E-11 | 1.1584587E-15 | 2.93792021E-19 | -5.20753147E-24 | 5.15087863E-28 | -3.68361393E-33 |
| 54 | 0 | 2.5357481E-08 | 1.14136997E-12 | -2.09898773E-16 | 1.80771983E-20 | -8.70458993E-25 | 1.83743606E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.9. The one at the object is
  calculated with the magnification.
- Field: 27.2 mm is the diagonal on the wafer. The height is half of it.
- Surface 18 is marked as aspheric in the patent, but its terms are not printed. It is entered as a
  sphere, and the trace shows that this is right.
- Stop: the text puts the diaphragm in this group of lenses. The table does not mark it. Surface 40
  is the only plane there without glass, so it is taken.
- Some spaces are filled with helium or thin air, with an index a little below that of normal air.
  The material column gives the index.
- With NA 0.9 the path difference on the axis is 0.17 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
