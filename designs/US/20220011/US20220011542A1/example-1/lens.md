# Camera lens, 15 elements, 17.9 mm, f/1.44

- lens: US20220011542A1/example-1
- source: US20220011542A1
- example: Example 1 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.9
- f_number: 1.44
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "IMAGING LENS AND IMAGING APPARATUS". It has
15 elements and 5 aspheric surfaces. The focal length is 17.9 mm at f/1.44, with a half field of
39.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.5066 | 2.26 | 1.58313 / 59.46 | element 1, asphere |
| 2 | 14.3565 | 11.0287 | air | asphere |
| 3 | -100.1648 | 1.02 | 1.58313 / 59.46 | element 2 |
| 4 | 18.6299 | 7.05 | 1.8919 / 37.13 | element 3 |
| 5 | -75.498 | 0.97 | 1.48749 / 70.42 | element 4 |
| 6 | 42.5062 | 4.8671 | air |  |
| 7 | -20.6733 | 3.28 | 1.58313 / 59.46 | element 5, asphere |
| 8 | -13.9817 | 1.66 | 2.00069 / 25.43 | element 6 |
| 9 | -31.4975 | 0.3 | air |  |
| 10 | 89.0372 | 4.11 | 1.95375 / 32.32 | element 7 |
| 11 | -38.477 | 3.139 | air |  |
| 12 | infinity | 6.58 | air | stop |
| 13 | 28.6629 | 8.18 | 1.59282 / 68.62 | element 8 |
| 14 | -19.7999 | 0.91 | 1.85451 / 25.15 | element 9 |
| 15 | infinity | 0.4007 | air |  |
| 16 | infinity | 5.85 | 1.7725 / 49.61 | element 10 |
| 17 | -15.454 | 1.09 | 1.85451 / 25.15 | element 11 |
| 18 | -209.9846 | 0.1389 | air |  |
| 19 | 45.3596 | 4.16 | 2.00272 / 19.32 | element 12 |
| 20 | -45.3596 | 0.4 | air |  |
| 21 | 16.1711 | 1.3856 | 1.8061 / 40.73 | element 13, asphere |
| 22 | 11.0173 | 6.72 | air | asphere |
| 23 | 363.2443 | 2.28 | 1.603 / 65.46 | element 14 |
| 24 | -62.1067 | 0.92 | 1.84667 / 23.79 | element 15 |
| 25 | infinity | 8.4141 | air |  |
| 26 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 27 | infinity | 1.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.8510739 | 8.2101298E-05 | -9.5739997E-06 | 5.9588626E-07 | -3.0455959E-08 | -1.9480492E-09 | 4.086445E-10 | -1.4919699E-11 |
| 2 | -5.3296751 | 3.1069943E-04 | -1.0193003E-05 | -9.9029127E-07 | 7.4165898E-09 | 5.8171636E-09 | 1.7037688E-10 | -1.6321215E-11 |
| 7 | -4.0025899 | -5.978984E-05 | 4.0272162E-07 | -1.2393722E-06 | 3.9428093E-07 | -3.5102283E-08 | -2.4364513E-09 | 3.7344047E-10 |
| 21 | -6.0000027 | -1.5689881E-05 | -6.5802732E-06 | -6.92551E-07 | 1.4479909E-08 | 1.4122715E-08 | -3.4964926E-10 | -7.5590845E-11 |
| 22 | -2.4211109 | 3.006597E-05 | -1.9431301E-05 | 3.3138973E-06 | -4.3716353E-07 | 2.8105186E-08 | 1.7441042E-09 | -1.5417488E-10 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 1 | -1.825772E-13 | -2.7147724E-14 | 3.4618551E-15 | -2.7227826E-18 | -6.6705344E-18 | 1.4994304E-19 |
| 2 | -1.4903567E-12 | -2.874621E-13 | 5.1753338E-14 | -2.5285882E-15 | 4.0808858E-17 | -8.7993111E-21 |
| 7 | 3.9820245E-11 | -6.3260902E-12 | -2.00734E-13 | 7.3073525E-14 | -4.4848603E-15 | 9.4036412E-17 |
| 21 | 6.1173246E-12 | -9.6603698E-13 | 7.7251258E-14 | 1.1107596E-15 | -3.0214962E-16 | 7.8465436E-18 |
| 22 | -2.3068826E-11 | 1.2815061E-12 | 2.3110962E-13 | -2.7371328E-14 | 1.2010839E-15 | -2.1499728E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.9 | mm | 0.0716 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 1.1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20220011542_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d12 = 6.58, 4.08; d22 = 6.72, 9.22.
