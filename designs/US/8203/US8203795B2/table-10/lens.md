# Camera lens, 12 elements, 59.3 mm, f/2.86

- lens: US8203795B2/table-10
- source: US8203795B2
- example: Table 10 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 59.3
- f_number: 2.86
- half_field_deg: 13.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Macro-lens system and photographing
apparatus having the same". It has 12 elements and one aspheric surface. The focal length is 59.3 mm
at f/2.86, with a half field of 13.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.558 | 1.1 | 1.84666 / 23.8 | element 1 |
| 2 | 24.298 | 6 | 1.6178 / 63.4 | element 2 |
| 3 | -177.589 | 0.1 | air |  |
| 4 | 29.064 | 3.85 | 1.73968 / 49 | element 3, asphere |
| 5 | 965.867 | 2 | air |  |
| 6 | infinity | 1 | 1.56883 / 56 | element 4 |
| 7 | 18.094 | 3.22 | air |  |
| 8 | -70.118 | 1 | 1.5168 / 64.2 | element 5 |
| 9 | 17.623 | 2.9 | 1.84666 / 23.8 | element 6 |
| 10 | 31.254 | 10.94 | air |  |
| 11 | 45.769 | 1.39 | 1.84666 / 23.8 | element 7 |
| 12 | 68.03 | 0.98 | air |  |
| 13 | 134.285 | 1.78 | 1.497 / 81.6 | element 8 |
| 14 | -134.285 | 1.5 | air |  |
| 15 | infinity | 22.0052 | air | stop |
| 16 | -244.231 | 1 | 1.84666 / 23.8 | element 9 |
| 17 | 37.427 | 5.22 | 1.6968 / 55.5 | element 10 |
| 18 | -47.2 | 0.1 | air |  |
| 19 | 54.936 | 3.6 | 1.7725 / 49.6 | element 11 |
| 20 | -295.683 | 11.7148 | air |  |
| 21 | -72.217 | 1.5 | 1.48749 / 70.4 | element 12 |
| 22 | 72.217 | 19.3 | air |  |
| 23 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | -1.4452E-06 | -2.54447E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 59.3 | mm | 0.237 | printed | the lens table of Table 10 |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | the lens table of Table 10 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US008203795_Example05P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- An AI read the variable spaces from the text of the patent.
