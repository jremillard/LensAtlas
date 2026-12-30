# Lithography lens for 248 nm, NA 0.88, table 2

- lens: US6633365B2/table-2
- source: US6633365B2
- example: Table 2, in text.md
- type: lithography, lenses
- elements: 31
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.88
- wavelength_um: 0.2484
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 248 nm, by Nikon, from
the patent "Projection optical system and exposure apparatus having the projection optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 59.860116 from surface 1.
- Stop: surface 44.
- Numerical aperture at the object 0.176.
- Field: image heights up to 11.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 8 | 1.50839 |  |
| 2 | infinity | 1.000057 | air |  |
| 3 | 1403.48221 | 51.631197 | 1.50839 |  |
| 4 | -1152.72543 | 1 | air |  |
| 5 | 861.42926 | 30.179322 | 1.50839 |  |
| 6 | -400.84453 | 1 | air |  |
| 7 | 495.38628 | 28.026479 | 1.50839 |  |
| 8 | -562.2323 | 14.095688 | air |  |
| 9 | 649.18244 | 21.280878 | 1.50839 |  |
| 10 | -1013.37837 | 1 | air |  |
| 11 | 3092.07241 | 14 | 1.50839 |  |
| 12 | 166.35775 | 19.854085 | air |  |
| 13 | -476.81062 | 14 | 1.50839 |  |
| 14 | 255.41661 | 20.350602 | air |  |
| 15 | -212.20765 | 14 | 1.50839 |  |
| 16 | 435.59405 | 23.589033 | air |  |
| 17 | -163.47384 | 14.140578 | 1.50839 |  |
| 18 | 4551.95559 | 24.17576 | air |  |
| 19 | -178.92869 | 30.049724 | 1.50839 |  |
| 20 | -224.97144 | 2.988277 | air |  |
| 21 | -309.81127 | 41.276937 | 1.50839 |  |
| 22 | -222.7567 | 2.872022 | air |  |
| 23 | -1066.67182 | 49.550014 | 1.50839 |  |
| 24 | -261.20998 | 5.06453 | air |  |
| 25 | -1368401.4891 | 51 | 1.50839 |  |
| 26 | -336.67038 | 1 | air |  |
| 27 | 481.86914 | 51 | 1.50839 |  |
| 28 | -8792.77756 | 1 | air |  |
| 29 | 258.2746 | 49.373247 | 1.50839 |  |
| 30 | 521.24921 | 1.706975 | air |  |
| 31 | 180.77301 | 35.242789 | 1.50839 |  |
| 32 | 239.84826 | 8.626663 | air |  |
| 33 | 298.84455 | 24.199673 | 1.50839 |  |
| 34 | 159.97919 | 35.781478 | air |  |
| 35 | 2706.72147 | 14 | 1.50839 |  |
| 36 | 143.78515 | 56.721169 | air | asphere |
| 37 | -177.8773 | 14 | 1.50839 | asphere |
| 38 | 808.4838 | 34.499414 | air |  |
| 39 | -189.07807 | 14 | 1.50839 |  |
| 40 | -4500 | 10.651612 | air | asphere |
| 41 | -1095.44138 | 40.107177 | 1.50839 |  |
| 42 | -258.78592 | 1 | air |  |
| 43 | 78415.53819 | 43.067991 | 1.50839 |  |
| 44 | -378.82882 | 5.055203 | air | stop |
| 45 | 952.62514 | 48.910744 | 1.50839 |  |
| 46 | -570.25291 | 1.138429 | air |  |
| 47 | 506.01529 | 50 | 1.50839 |  |
| 48 | -897.00143 | 15.158591 | air |  |
| 49 | -474.45854 | 29 | 1.50839 | asphere |
| 50 | -540.89354 | 7.614732 | air |  |
| 51 | 420.50275 | 39 | 1.50839 |  |
| 52 | 3387.32378 | 4.903887 | air |  |
| 53 | 244.29595 | 40.10406 | 1.50839 |  |
| 54 | 427.65954 | 2.382931 | air |  |
| 55 | 166.87288 | 41.055103 | 1.50839 |  |
| 56 | 297.93827 | 1.050956 | air |  |
| 57 | 181.43794 | 38.179053 | 1.50839 |  |
| 58 | 723.27523 | 4.938823 | air |  |
| 59 | 1152.71012 | 18.33903 | 1.50839 |  |
| 60 | 132.78132 | 1 | air |  |
| 61 | 110.72777 | 77.251684 | 1.50839 |  |
| 62 | 1270.40584 | 2.5 | air |  |

The number in the material column is the index at 248.4 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 36 | 0 | -1.81334E-09 | -3.86127E-13 | -2.50729E-17 | 3.40803E-21 | -9.56332E-25 | 1.23696E-28 | -1.02868E-32 | 3.12692E-37 |
| 37 | 0 | -2.74792E-09 | 5.91295E-13 | 1.0146E-17 | -6.49406E-21 | 1.46673E-24 | -1.99948E-28 | 1.10641E-32 | -1.5314E-37 |
| 40 | 0 | 7.57298E-09 | 1.94318E-13 | -1.14312E-17 | -3.25024E-22 | 8.11964E-26 | -7.33478E-30 | 3.44978E-34 | -5.93551E-39 |
| 49 | 0.135621 | -1.32068E-10 | -2.54077E-15 | -5.20547E-19 | 1.00941E-23 | -1.04925E-28 | -1.0274E-32 | 5.10544E-37 | -9.0969E-42 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.2 |  | 0.0008 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.88. The one at the object is
  calculated with the magnification.
- Stop: not marked in the text. The chief ray of the edge of the field, if it is parallel to the
  axis at the wafer, meets the axis inside a lens, 5.8 mm in front of surface 44. That surface is
  taken.
- Direction: the patent prints the table from the wafer to the mask. It is turned round here, so
  surface 1 is the last surface of the patent.
- Field: the largest image height is 11.6 mm.
- With NA 0.88 the path difference on the axis is 0.024 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
