# Lithography lens for 248 nm, NA 0.89, table 1

- lens: US6633365B2/table-1
- source: US6633365B2
- example: Table 1, in text.md
- type: lithography, lenses
- elements: 32
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.89
- wavelength_um: 0.2484
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 248 nm, by Nikon, from
the patent "Projection optical system and exposure apparatus having the projection optical system".
A liquid between the lens and the wafer raises the numerical aperture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 31.664788 from surface 1.
- Stop: surface 42.
- Numerical aperture at the object 0.2225.
- Field: image heights up to 11.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 8 | 1.50839 |  |
| 2 | infinity | 2.35532 | air |  |
| 3 | -1827.22708 | 17.664657 | 1.50839 |  |
| 4 | -436.06541 | 1.000136 | air |  |
| 5 | -658.39254 | 19.840462 | 1.50839 |  |
| 6 | -366.04498 | 1.987632 | air |  |
| 7 | 632.2453 | 28.789242 | 1.50839 |  |
| 8 | -230.21868 | 1 | air |  |
| 9 | 746.67387 | 23.387796 | 1.50839 |  |
| 10 | -347.51785 | 1 | air |  |
| 11 | -577.40909 | 14 | 1.50839 |  |
| 12 | 192.32222 | 16.483492 | air |  |
| 13 | -377.23568 | 14 | 1.50839 |  |
| 14 | 385.99461 | 19.137169 | air |  |
| 15 | -162.14317 | 14 | 1.50839 |  |
| 16 | 419.25972 | 18.615775 | air |  |
| 17 | -211.19874 | 14.019437 | 1.50839 | asphere |
| 18 | 1560.80134 | 30.818682 | air |  |
| 19 | -176.14016 | 30.090705 | 1.50839 |  |
| 20 | -227.90224 | 2.944573 | air |  |
| 21 | -325.56504 | 41.299164 | 1.50839 | asphere |
| 22 | -207.87392 | 2.310847 | air |  |
| 23 | -814.49441 | 53.118722 | 1.50839 |  |
| 24 | -254.06189 | 1 | air |  |
| 25 | -22205.61483 | 51 | 1.50839 |  |
| 26 | -359.57299 | 1 | air |  |
| 27 | 361.32067 | 51 | 1.50839 |  |
| 28 | 8019.3368 | 1 | air |  |
| 29 | 267.98451 | 50.68102 | 1.50839 |  |
| 30 | 760.94438 | 3.651342 | air |  |
| 31 | 199.92054 | 35.657146 | 1.50839 |  |
| 32 | 233.72917 | 9.365299 | air |  |
| 33 | 277.47625 | 24.726155 | 1.50839 |  |
| 34 | 162.70945 | 36.940676 | air | asphere |
| 35 | -4602.19163 | 14 | 1.50839 | asphere |
| 36 | 154.09821 | 55.54684 | air | asphere |
| 37 | -163.09868 | 14 | 1.50839 | asphere |
| 38 | 721.3971 | 36.502361 | air |  |
| 39 | -169.78783 | 14 | 1.50839 |  |
| 40 | -72641.42689 | 13.483698 | air | asphere |
| 41 | -576.34104 | 38.438778 | 1.50839 |  |
| 42 | -221.09486 | 1 | air | stop |
| 43 | -11327.06579 | 41.353623 | 1.50839 |  |
| 44 | -363.414 | 3.793818 | air |  |
| 45 | 1079.6564 | 48.373958 | 1.50839 | asphere |
| 46 | -534.19578 | 1 | air |  |
| 47 | 417.61955 | 49 | 1.50839 |  |
| 48 | -1423.09713 | 16.111594 | air |  |
| 49 | -535.805 | 30 | 1.50839 |  |
| 50 | -684.32388 | 5.23116 | air |  |
| 51 | 349.92079 | 39 | 1.50839 |  |
| 52 | 1486.19304 | 2.993584 | air |  |
| 53 | 256.84706 | 38.713118 | 1.50839 |  |
| 54 | 514.79368 | 1.166541 | air |  |
| 55 | 173.82425 | 39.899826 | 1.50839 |  |
| 56 | 316.44413 | 1.068326 | air |  |
| 57 | 163.5187 | 38.288622 | 1.50839 |  |
| 58 | 487.23542 | 4.822898 | air |  |
| 59 | 704.03874 | 18.915187 | 1.50839 |  |
| 60 | 184.30485 | 1 | air |  |
| 61 | 144.83885 | 81.380761 | 1.50839 |  |
| 62 | 278.38803 | 0.5 | 1.38000 |  |

The number in the material column is the index at 248.4 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 17 | 0 | 3.74153E-08 | 1.39807E-12 | 6.02273E-17 | 2.89281E-20 | -1.09996E-23 | 9.66189E-28 | 0 |
| 21 | 0 | -8.26617E-10 | 1.52893E-13 | 1.05637E-18 | 9.04672E-24 | 3.26047E-26 | 1.78192E-31 | -6.56718E-35 |
| 34 | 0 | -2.17828E-09 | -1.99483E-13 | -3.46439E-17 | -8.16535E-22 | -1.43334E-25 | 2.29911E-29 | 1.64178E-33 |
| 35 | 0 | 8.91861E-09 | -3.59788E-13 | 2.18558E-17 | 6.33586E-21 | 3.17617E-25 | -9.14859E-29 | 3.92754E-33 |
| 36 | 0 | -3.98482E-09 | -3.75195E-13 | 6.0948E-17 | 1.78686E-20 | 1.1208E-25 | 1.41732E-28 | -3.14821E-32 |
| 37 | 0 | -7.41662E-10 | 6.03176E-13 | 9.9626E-18 | -5.00372E-21 | 2.74589E-24 | -1.7361E-28 | -5.56996E-33 |
| 40 | 0 | 6.66892E-09 | 8.34628E-14 | -9.05999E-18 | 2.75733E-22 | 5.77535E-26 | -7.00442E-30 | 2.29827E-34 |
| 45 | 0 | -1.08661E-12 | -1.1599E-14 | 2.52101E-19 | -3.26093E-23 | 2.49918E-27 | -8.26218E-32 | 1.0589E-36 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.89. The one at the object is
  calculated with the magnification.
- Misprint: the term C_6 of surface 47 of the printed table is printed as 0.139807 x 10^-11.
  -0.139807 x 10^-11 is used. The path difference falls to that of the other table.
- Stop: not marked in the text. The chief ray of the edge of the field, if it is parallel to the
  axis at the wafer, meets the axis inside a lens, 5.0 mm in front of surface 42. That surface is
  taken.
- Direction: the patent prints the table from the wafer to the mask. It is turned round here, so
  surface 1 is the last surface of the patent.
- Field: the largest image height is 11.6 mm.
- Magnification: the head of the table prints 1/5. The table gives 1/4.
- Water: the last space, of index 1.38, is the immersion liquid.
- With this correction the path difference on the axis at NA 0.89 is 0.04 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
