# Camera lens, 9 elements, 28.2 mm, f/2.06

- lens: US10191254B2/example-10
- source: US10191254B2
- example: Example 10 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.2
- f_number: 2.06
- half_field_deg: 38.27
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SONY CORPORATION from the patent "Wide-angle lens and imaging unit". It has 9
elements and 6 aspheric surfaces. The focal length is 28.2 mm at f/2.06, with a half field of 38.27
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
- Half field: 38.27 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.567 | 1.4 | 1.487489 / 70.4 | element 1 |
| 2 | 15.271 | 10.231 | air |  |
| 3 | -17.441 | 0.8 | 1.58144 / 40.9 | element 2 |
| 4 | -1782.041 | 0.2 | air |  |
| 5 | 36.075 | 1 | 1.846663 / 23.8 | element 3 |
| 6 | 26.243 | 6.348 | 1.496997 / 81.6 | element 4 |
| 7 | -27.198 | 0.2 | air |  |
| 8 | 33.775 | 5.458 | 1.772502 / 49.5 | element 5, asphere |
| 9 | -39.765 | 2.3 | air | asphere |
| 10 | infinity | 2.3 | air | stop |
| 11 | 44.681 | 1 | 1.58313 / 59.5 | element 6, asphere |
| 12 | 18.127 | 8.871 | air | asphere |
| 13 | -44.784 | 3.142 | 1.58313 / 59.5 | element 7, asphere |
| 14 | -19.714 | 2.428 | air | asphere |
| 15 | -137.164 | 5.845 | 1.496997 / 81.6 | element 8 |
| 16 | -19.682 | 5.367 | air |  |
| 17 | -32.556 | 1.3 | 1.846663 / 23.8 | element 9 |
| 18 | 250 | 15.309 | air |  |
| 19 | infinity | 2.5 | 1.516798 / 64.2 |  |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -4.52E-06 | -4.73E-08 | 4.64E-10 | -3.5E-13 |
| 9 | 0 | 1.82E-05 | -6.29E-08 | 5.57E-10 | -6.15E-13 |
| 11 | 0 | -5.29E-05 | 3.38E-07 | -1.35E-09 | 0 |
| 12 | 0 | -5.19E-05 | 3.65E-07 | -1.3E-09 | -3.7E-12 |
| 13 | 0 | 0 | 3.09E-07 | -8.76E-10 | 1.1E-12 |
| 14 | 0 | 2.68E-05 | 2.47E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.2 | mm | 0.113 | printed | the lens table of Example 10 |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | the lens table of Example 10 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US010191254_Example10P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
