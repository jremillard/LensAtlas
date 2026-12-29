# Lithography lens for 248 nm, NA 0.6

- lens: US5969803A/embodiment-3
- source: US5969803A
- example: Third embodiment, Table 3, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.2484
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon. Four groups of lenses, all of
fused silica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the patent.

## System

- Object at a distance of 92.999441 from surface 1.
- Stop: surface 39.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 702.45609 | 18 | 1.508379 |  |
| 2 | 292.57435 | 4.352963 | air |  |
| 3 | 546.05451 | 21.169584 | 1.508379 |  |
| 4 | -365.76054 | 0.5 | air |  |
| 5 | 324.86938 | 19.817241 | 1.508379 |  |
| 6 | -1291.26179 | 0.5 | air |  |
| 7 | 208.97191 | 24.835112 | 1.508379 |  |
| 8 | -800.15862 | 0.50005 | air |  |
| 9 | 155.87832 | 18 | 1.508379 |  |
| 10 | 85.95118 | 10.043502 | air |  |
| 11 | 155.3762 | 12.5 | 1.508379 |  |
| 12 | 97.44176 | 16.116339 | air |  |
| 13 | -820.3025 | 13.030556 | 1.508379 |  |
| 14 | 165.47092 | 16.254567 | air |  |
| 15 | -225.33489 | 14.3132 | 1.508379 |  |
| 16 | 434.81553 | 17.557234 | air |  |
| 17 | -128.90823 | 12.958496 | 1.508379 |  |
| 18 | -1571.40742 | 11.041198 | air |  |
| 19 | -219.83121 | 18.000618 | 1.508379 |  |
| 20 | -149.72626 | 0.534009 | air |  |
| 21 | 547.43406 | 34.195779 | 1.508379 |  |
| 22 | -221.07422 | 0.500105 | air |  |
| 23 | 1789.14029 | 21.451201 | 1.508379 |  |
| 24 | -452.08676 | 0.500049 | air |  |
| 25 | 289.17848 | 32.277024 | 1.508379 |  |
| 26 | -551.04966 | 0.5 | air |  |
| 27 | 202.53136 | 26.972766 | 1.508379 |  |
| 28 | 328.68674 | 1.061663 | air |  |
| 29 | 141.36247 | 18 | 1.508379 |  |
| 30 | 117.80701 | 11.679622 | air |  |
| 31 | 189.50028 | 15.881455 | 1.508379 |  |
| 32 | 126.0803 | 27.337671 | air |  |
| 33 | -165.54773 | 12.5 | 1.508379 |  |
| 34 | 228.7925 | 30.744914 | air |  |
| 35 | -122.41469 | 15.783108 | 1.508379 |  |
| 36 | infinity | 14.787634 | air |  |
| 37 | -242.5665 | 18.003789 | 1.508379 |  |
| 38 | -190.83752 | 15.42511 | air |  |
| 39 | infinity | 17.692867 | air | stop |
| 40 | -1515.56466 | 29.747112 | 1.508379 |  |
| 41 | -202.63904 | 0.5 | air |  |
| 42 | infinity | 19.137374 | 1.508379 |  |
| 43 | -548.37451 | 0.5 | air |  |
| 44 | 365.01801 | 35.714381 | 1.508379 |  |
| 45 | -522.01266 | 11.33944 | air |  |
| 46 | -265.1318 | 18 | 1.508379 |  |
| 47 | -393.68064 | 0.5 | air |  |
| 48 | 285.54825 | 36.047364 | 1.508379 |  |
| 49 | -993.21023 | 0.5 | air |  |
| 50 | 149.49308 | 29.91338 | 1.508379 |  |
| 51 | 287.03744 | 0.563679 | air |  |
| 52 | 129.5862 | 42.64016 | 1.508379 |  |
| 53 | 307.42908 | 6.661474 | air |  |
| 54 | 658.06363 | 28.496307 | 1.508379 |  |
| 55 | 62.8428 | 25.034278 | air |  |
| 56 | 60.40037 | 19.49905 | 1.508379 |  |
| 57 | 128.40582 | 1.659962 | air |  |
| 58 | 171.80715 | 18.547668 | 1.508379 |  |
| 59 | 942.00274 | 16.680533 | air |  |

The number in the material column is the index at 248.4 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 16.680533 | mm | 0.067 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives the diameter of the field on the wafer, 26.4 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
