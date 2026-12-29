# Projection lens for a television tube, 140.2 mm, F/1

- lens: USRE35310E/table-iii
- source: USRE35310E
- example: Table III, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: see the table
- f_number: 1.0
- wavelength_um: 0.54607
- reading: AI

## Description

A lens for projection television, by U.S. Precision Lens, from the patent "Color corrected
projection lens". It throws the picture of a bright one-color tube on a large screen. A weak front
lens with aspheres corrects the errors of the wide beam, the lenses in the middle do the work, and a
strong negative lens stands at the tube. It is made for front projection with large magnifications.
The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | Z1 | Z2 | object distance |
|---|---|---|---|---|
| 1 | 140.2 | 19.81 | 4.16 | 3756.65 |
| 2 | 140.9 | 17.44 | 3 | 8248.759 |
| 3 | 139.4 | 22.71 | 5.99 | 2203.734 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.0413 | 19 | 1.49354 / 57.34 | asphere |
| 2 | 279.5864 | 20.102 | air | asphere |
| 3 | -270.8739 | 9 | 1.59495 / 30.70 | asphere |
| 4 | 270.8739 | 14.9593 | air | asphere |
| 5 | 171.0173 | 40.5796 | 1.51872 / 64.02 |  |
| 6 | -171.0173 | 0.2 | air |  |
| 7 | 83.7713 | 35.633 | 1.51872 / 64.02 |  |
| 8 | -1328.341 | 9.975 | air |  |
| 9 | 2057.521 | 8 | 1.59495 / 30.70 | asphere |
| 10 | 85.7104 | Z1 | air | asphere |
| 11 | 257.6417 | 19 | 1.49354 / 57.34 | asphere |
| 12 | -178.9754 | 25.2767 | air | asphere |
| 13 | -69.6645 | 5 | 1.49354 / 57.34 | asphere |
| 14 | 466.9425 | Z2 | air | asphere |
| 15 | infinity | 6.5 | 1.53700 / 50.00 |  |
| 16 | infinity | 4.81 | 1.42000 / 50.00 | cooling liquid |
| 17 | infinity | 5.75 | 1.57200 / 50.00 | glass of the tube |
| 18 | infinity | 0.0024 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.3258 | -1.1621E-07 | -4.9544E-11 | 1.8681E-14 | -6.7047E-18 | 1.1303E-21 | -6.9308E-26 |
| 2 | 1.3258 | 3.806E-09 | -6.2373E-12 | -2.5648E-15 | 2.7436E-18 | -5.4489E-22 | 6.9514E-26 |
| 3 | 1.3258 | -3.2858E-08 | -4.796E-12 | -1.6998E-16 | 2.1168E-19 | 1.9367E-23 | -7.8372E-27 |
| 4 | 1.3258 | 3.2858E-08 | 4.796E-12 | 1.6998E-16 | -2.1168E-19 | -1.9367E-23 | 7.8372E-27 |
| 9 | 1.3258 | -1.8988E-07 | 7.9851E-11 | -2.8921E-14 | 5.4158E-18 | -5.061E-22 | -7.2986E-28 |
| 10 | 1.3258 | 1.1973E-07 | 1.5072E-10 | -2.3489E-14 | 8.1292E-18 | 2.3668E-21 | -5.5905E-25 |
| 11 | 1.3258 | 5.1476E-08 | 1.3917E-11 | -2.1354E-14 | 9.6526E-19 | 2.4004E-21 | -8.5472E-25 |
| 12 | 1.3258 | 3.0763E-07 | -8.2701E-11 | -7.9401E-15 | 4.0372E-18 | -5.5063E-23 | -1.1513E-24 |
| 13 | 1.3258 | 1.6025E-07 | -3.3837E-10 | 8.2317E-14 | 3.3406E-17 | -1.6682E-20 | 2.3473E-25 |
| 14 | 1.3258 | -4.7493E-07 | -7.7318E-11 | 2.9802E-14 | -5.7967E-18 | 2.5949E-22 | -4.0005E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 140.2 | mm | 1 | printed | Table III, Table VII |
| f_2 | focal length | position 2 | 140.9 | mm | 1 | printed | Table III, Table VII |
| f_3 | focal length | position 3 | 139.4 | mm | 1 | printed | Table III, Table VII |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent is a reissue. The text shows changes with the marks Iadd and following, the tables are
  the same.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- Object distance: not printed, and no magnification either. It is chosen so that the paraxial image
  lies at the printed end of the table.
- The conic constant 1.3258 is printed once for all aspheres of Tables I to III.
- Surface 17: its line is missing in the text. Both materials beside it are printed. It is taken as
  flat, like its neighbors, the liquid and the glass of the tube.
- Asphere: three terms are printed without their decimal point, such as 51476E-07. They are read as
  .51476E-07.
- The table was read by an AI from the text of the patent and traced before it was taken.
