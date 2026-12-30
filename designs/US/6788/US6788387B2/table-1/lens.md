# Lithography lens for 248 nm, NA 0.8, table 1

- lens: US6788387B2/table-1
- source: US6788387B2
- example: Table 1, in text.md
- type: lithography, lenses
- elements: 55
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.8
- wavelength_um: 0.248338
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 248 nm, by Zeiss, from
the patent "Lithographic objective having a first lens group including only lenses having a positive
refractive power".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.3 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 52.9706 from surface 1, in a medium 0.99998200.
- Stop: surface 40.
- Numerical aperture at the object 0.2.
- Field: image heights up to 13.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1160.20105 | 13.5756 | 1.508373 |  |
| 2 | -363.46168 | 0.75 | 0.99998200 |  |
| 3 | 256.92295 | 20.1184 | 1.508373 |  |
| 4 | -429.93637 | 0.75 | 0.99998200 |  |
| 5 | 353.94471 | 15.3795 | 1.508373 |  |
| 6 | -1064.3463 | 0.75 | 0.99998200 | asphere |
| 7 | 365.62225 | 10.0788 | 1.508373 |  |
| 8 | 150.28204 | 24.6344 | 0.99998200 |  |
| 9 | -160.21163 | 7 | 1.508373 |  |
| 10 | 138.6901 | 21.4314 | 0.99998200 |  |
| 11 | -257.682 | 7 | 1.508373 |  |
| 12 | 280.52202 | 27.7747 | 0.99998200 |  |
| 13 | -122.86419 | 7 | 1.508373 |  |
| 14 | -524.02005 | 21.227 | 0.99998200 | asphere |
| 15 | -334.9936 | 27.7619 | 1.508373 |  |
| 16 | -142.00372 | 0.75 | 0.99998200 |  |
| 17 | -1079.51219 | 40.8554 | 1.508373 |  |
| 18 | -172.00795 | 0.75 | 0.99998200 |  |
| 19 | 438.67858 | 43.4 | 1.508373 |  |
| 20 | -378.94602 | 0.75 | 0.99998200 |  |
| 21 | 162.42382 | 51.1885 | 1.508373 |  |
| 22 | -5736.26278 | 0.75 | 0.99998200 | asphere |
| 23 | 165.15494 | 14.753 | 1.508373 |  |
| 24 | 110.95539 | 37.6018 | 0.99998200 |  |
| 25 | -2352.60464 | 7 | 1.508373 |  |
| 26 | 158.84317 | 34.9167 | 0.99998200 |  |
| 27 | -168.34448 | 7 | 1.508373 |  |
| 28 | 245.44885 | 39.3735 | 0.99998200 |  |
| 29 | -113.75821 | 7 | 1.508373 |  |
| 30 | 666.8588 | 23.5469 | 0.99998200 |  |
| 31 | -278.47485 | 16.7462 | 1.508373 |  |
| 32 | -195.62311 | 0.75 | 0.99998200 |  |
| 33 | 1596621.3049 | 37.6629 | 1.508373 |  |
| 34 | -223.02293 | 0.75 | 0.99998200 |  |
| 35 | 2651.21287 | 31.3744 | 1.508373 |  |
| 36 | -371.06734 | 0.75 | 0.99998200 |  |
| 37 | 1313.12466 | 25.1961 | 1.508373 |  |
| 38 | -666.161 | 0 | 0.99998200 |  |
| 39 | infinity | 9.5632 | 0.99998200 |  |
| 40 | 812.62806 | 22.4028 | 1.508373 | stop |
| 41 | -1458.91764 | 10.9629 | 0.99998200 |  |
| 42 | 344.45037 | 42.1137 | 1.508373 |  |
| 43 | -765.47811 | 29.1268 | 0.99998200 |  |
| 44 | -250.24553 | 7 | 1.508373 |  |
| 45 | -632.30447 | 15.5964 | 0.99998200 |  |
| 46 | -398.61314 | 20.584 | 1.508373 |  |
| 47 | -242.623 | 1.201 | 0.99998200 |  |
| 48 | 143.95358 | 37.105 | 1.508373 |  |
| 49 | 419.96225 | 0.8946 | 0.99998200 |  |
| 50 | 120.37736 | 30.9217 | 1.508373 |  |
| 51 | 263.87928 | 14.8885 | 0.99998200 |  |
| 52 | 1886.79345 | 7.6305 | 1.508373 |  |
| 53 | 277.58693 | 3.7474 | 0.99998200 |  |
| 54 | 144.27214 | 50.1938 | 1.508373 |  |
| 55 | 423.41846 | 15 | 0.99998200 |  |

The number in the material column is the index at 248.3 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | -1.0457918E-07 | 3.7706931E-12 | 6.1848526E-17 | -1.3820933E-20 | 3.6532387E-25 | -1.1262277E-29 |
| 14 | -45.32178 | 1.938678E-08 | -2.2407622E-12 | -4.2016344E-16 | 4.5154959E-20 | -1.9814724E-24 | -4.3279363E-29 |
| 22 | 0 | 5.7428624E-09 | 2.2697489E-13 | -7.1160755E-19 | -7.2410634E-22 | 3.2264998E-26 | -5.5715555E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.8. The one at the object is
  calculated with the magnification.
- Misprint: the object distance is printed as 20.9706. 52.9706 is used. The printed length of 1000
  mm and the magnification follow only so.
- Misprint: the conic constant of the lens L107 with the opposite sign: it is printed as 45.32178.
  -45.32178 is used. Only so do the rays meet in one point.
- Field: a slit of 8 x 26 mm at the image.
- Stop: the printed diaphragm lies at the front of this lens.
- Gas: the table gives the gas between the lenses with its own index, a little below 1.
- With this correction the path difference on the axis at NA 0.8 is 0.028 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
