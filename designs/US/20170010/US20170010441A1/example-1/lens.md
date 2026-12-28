# Camera lens, 9 elements, 35.328 mm, f/2.09

- lens: US20170010441A1/example-1
- source: US20170010441A1
- example: Example 1 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.328
- f_number: 2.09
- half_field_deg: 23.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "IMAGING LENS AND IMAGING APPARATUS". It has 9
elements and 4 aspheric surfaces. The focal length is 35.328 mm at f/2.09, with a half field of 23.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.07692 | 2.794 | 1.883 / 40.76 | element 1 |
| 2 | 192.30769 | 0.1 | air |  |
| 3 | 26.31582 | 4.01 | 1.755 / 52.32 | element 2 |
| 4 | infinity | 0.925 | 1.89286 / 20.36 | element 3 |
| 5 | 82.50135 | 3.214 | air |  |
| 6 | -249.99982 | 0.85 | 1.755 / 52.32 | element 4 |
| 7 | 19.88862 | 7.498 | air |  |
| 8 | infinity | 3.994 | air | stop |
| 9 | 62.31229 | 3.125 | 1.61881 / 63.85 | element 5, asphere |
| 10 | -21.92593 | 0.225 | air | asphere |
| 11 | -20.27815 | 4.385 | 1.7725 / 49.6 | element 6 |
| 12 | -10.33058 | 0.86 | 1.60342 / 38.03 | element 7 |
| 13 | 21.89752 | 7.5 | 1.7725 / 49.6 | element 8 |
| 14 | -21.89752 | 5.519 | air |  |
| 15 | -14.20456 | 1 | 1.51633 / 64.06 | element 9, asphere |
| 16 | -96.37645 | 8.806 | air | asphere |
| 17 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 18 | infinity | 1.787 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 9 | -1.04748686 | -1.2643757E-18 | 1.0564294E-04 | -8.4672574E-05 | -4.0381816E-05 | 5.4863043E-05 | -1.8547523E-05 | 7.190582E-07 |
| 10 | -0.54007933 | -1.6447749E-18 | 1.3648227E-04 | -1.8257331E-05 | -1.475082E-04 | 1.3195012E-04 | -4.3615873E-05 | 2.5433238E-06 |
| 15 | -2.6703883 | -1.9493628E-18 | -2.5784133E-04 | 2.7063703E-04 | -1.1145518E-04 | 1.3088266E-05 | 2.9935319E-06 | -8.865308E-07 |
| 16 | 9.635854 | -3.1677145E-18 | -1.1573006E-05 | 6.7399444E-05 | -2.2887143E-05 | 2.1959363E-08 | 9.7674734E-07 | -3.6780866E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 9 | 1.0273073E-06 | -2.320972E-07 | 2.3251601E-10 | 6.8269048E-09 | -9.6610366E-10 | -1.0773615E-11 | 1.8361819E-11 |
| 10 | 1.9712984E-06 | -3.9405286E-07 | -2.7267968E-08 | 1.3302317E-08 | -2.2666307E-10 | -2.2810661E-10 | 1.2408051E-11 |
| 15 | 7.460233E-09 | 1.880599E-08 | -1.4435222E-09 | -1.6166265E-10 | 2.3633018E-11 | 8.1185882E-14 | -1.4708308E-13 |
| 16 | -3.5471268E-08 | 3.4858475E-09 | 5.0526237E-10 | -7.5632002E-11 | -2.8646816E-12 | 7.4736294E-13 | -5.0468383E-16 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 9 | -1.874242E-12 | -3.8276515E-14 | 1.836762E-14 | -9.0677432E-16 |
| 10 | 2.0954425E-12 | -1.6023253E-13 | -8.2114964E-15 | 7.4848161E-16 |
| 15 | 6.7434567E-15 | 1.9896264E-16 | -2.8464253E-17 | 8.5380389E-19 |
| 16 | -3.7482823E-15 | 8.0823827E-17 | 7.8330549E-18 | -2.782782E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.328 | mm | 0.141 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 1.787 | mm | 0.0177 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20170010441_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The text prints the radius of surface 10 with the other sign. With the sign used here, which is
  that of the Zemax file, the printed focal length follows.
