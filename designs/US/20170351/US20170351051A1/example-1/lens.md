# Camera lens, 10 elements, 22.377 mm, f/2.06

- lens: US20170351051A1/example-1
- source: US20170351051A1
- example: Example 1 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.377
- f_number: 2.06
- half_field_deg: 32.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "IMAGING LENS AND IMAGING APPARATUS". It has
10 elements and 4 aspheric surfaces. The focal length is 22.377 mm at f/2.06, with a half field of
32.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.50599 | 1.09 | 1.51633 / 64.14 | element 1 |
| 2 | 13.05602 | 10.74 | air |  |
| 3 | 32.33553 | 5.21 | 1.883 / 40.76 | element 2 |
| 4 | -17.32 | 0.89 | 1.68893 / 31.07 | element 3 |
| 5 | infinity | 3.73 | air |  |
| 6 | infinity | 3.77 | air | stop |
| 7 | -36.88742 | 1.3 | 1.84887 / 40.12 | element 4, asphere |
| 8 | 120.80883 | 0.42 | air | asphere |
| 9 | infinity | 4.56 | 1.816 / 46.62 | element 5 |
| 10 | -10.975 | 0.91 | 1.68893 / 31.07 | element 6 |
| 11 | 446.78 | 3.79 | 1.883 / 40.76 | element 7 |
| 12 | -15.5086 | 2.312 | air |  |
| 13 | -32.42595 | 1.75 | 1.80312 / 40.54 | element 8, asphere |
| 14 | 2385.05256 | 5.764 | air | asphere |
| 15 | -205.25324 | 1.1 | 1.7847 / 26.29 | element 9 |
| 16 | 33.79 | 3.98 | 1.804 / 46.58 | element 10 |
| 17 | -96.69231 | 10.862 | air |  |
| 18 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 19 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 7 | 0 | 1.5073532E-04 | -1.1467085E-04 | -2.5158022E-05 | 2.7115028E-05 | -2.6530657E-06 | -2.7494956E-06 | 6.4552685E-07 |
| 8 | 0 | 2.5439114E-04 | -9.1808037E-05 | 7.5153059E-06 | 3.4413909E-05 | -9.349384E-06 | -2.5271341E-06 | 1.2301067E-06 |
| 13 | 0 | 1.1475882E-04 | 9.4330279E-05 | 4.0970098E-06 | -1.6458052E-07 | -1.3961895E-08 | -8.0154932E-10 | 1.6071861E-10 |
| 14 | 0 | 2.2255579E-05 | 1.4188125E-04 | -5.2116815E-08 | -3.3414964E-07 | -2.903835E-09 | 2.9999049E-09 | 4.5010731E-10 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 7 | 1.1322721E-07 | -4.7857408E-08 | -1.0785306E-09 | 1.8203001E-09 | -7.5189036E-11 | -3.8314367E-11 | 2.9096315E-12 |
| 8 | 5.2583751E-08 | -7.6395204E-08 | 2.89255E-09 | 2.6477596E-09 | -2.0845725E-10 | -5.2489457E-11 | 5.4161891E-12 |
| 13 | 3.6880972E-11 | 4.3306258E-12 | 2.2470515E-13 | -3.4824709E-14 | -1.766062E-14 | -1.0771212E-15 | -1.8639544E-16 |
| 14 | 3.7798784E-11 | 5.316373E-12 | -9.2257398E-13 | -2.5562964E-13 | 1.1944812E-14 | -2.0402486E-15 | -1.4848757E-16 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 7 | 4.2481861E-13 | -4.1411358E-14 | -1.9323433E-15 | 2.1635158E-16 |
| 8 | 5.5711588E-13 | -6.6500124E-14 | -2.4586981E-15 | 3.2167677E-16 |
| 13 | 2.8875371E-17 | 4.7797588E-18 | 5.1689957E-19 | -9.3666797E-20 |
| 14 | 2.8123105E-17 | 1.1218178E-17 | 1.879516E-19 | -1.2793914E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.377 | mm | 0.0895 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20170351051_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d12 = 2.312, 2.984; d14 = 5.764, 5.092.
