# Camera lens, 10 elements, 27.74 mm, f/3.61

- lens: US20160313535A1/example-1
- source: US20160313535A1
- example: Example 1 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.74
- f_number: 3.61
- half_field_deg: 26.21
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens from the patent "OPTICAL SYSTEM AND IMAGING APPARATUS INCLUDING THE SAME". It has 10
elements and 3 aspheric surfaces. The focal length is 27.74 mm at f/3.61, with a half field of 26.21
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -197.665 | 0.5 | 1.58313 / 59.5 | element 1 |
| 2 | 8.009 | 3.03 | air | asphere |
| 3 | 34.792 | 1.84 | 1.80518 / 25.4 | element 2 |
| 4 | -34.792 | 2.55 | air |  |
| 5 | -39.399 | 1.22 | 1.7725 / 49.6 | element 3 |
| 6 | -24.094 | 1.67 | air |  |
| 7 | -23.519 | 0.6 | 1.95375 / 32.3 | element 4 |
| 8 | 82.44 | 0.95 | air |  |
| 9 | infinity | 1.9 | air |  |
| 10 | infinity | 0.61 | air | stop |
| 11 | 16.94 | 5.23 | 1.51823 / 58.9 | element 5 |
| 12 | -16.94 | 2.75 | air |  |
| 13 | -12.932 | 0.65 | 1.90366 / 31.3 | element 6 |
| 14 | -143.739 | 0.15 | air |  |
| 15 | 26.215 | 4.23 | 1.497 / 81.5 | element 7 |
| 16 | -18.292 | 0.15 | air |  |
| 17 | 64.432 | 2.97 | 1.58313 / 59.5 | element 8, asphere |
| 18 | -17.234 | 0.29 | air | asphere |
| 19 | infinity | 0.94 | air |  |
| 20 | 51.516 | 1.22 | 1.95906 / 17.5 | element 9 |
| 21 | 332.148 | 0.45 | 1.83481 / 42.7 | element 10 |
| 22 | 16.99 | 29.28 | air |  |
| 23 | infinity | 1 | 1.51633 / 64.1 |  |
| 24 | infinity | 12.28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.76791E-04 | -2.65273E-06 | 7.81442E-09 | -6.68614E-10 |
| 17 | 0 | -7.23379E-05 | -1.23764E-08 | -2.58452E-09 | 1.02225E-10 |
| 18 | 0 | 6.10927E-05 | 1.3072E-07 | -2.33941E-09 | 1.12506E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.74 | mm | 0.111 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 12.28 | mm | 0.0491 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20160313535_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d19 = 0.94, 8.75, 0.94, 10.32; d22 = 29.28, 21.47, 29.87, 20.49.
