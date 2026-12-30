# Zoom lens, 24 elements, 10 to 440 mm, f/1.75 to 3

- lens: US7583449B2/example-5
- source: US7583449B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 24
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 440
- f_number: 1.75 to 3
- half_field_deg: 28.8 to 0.715
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 24 elements and one aspheric surface. The focal length is 10 to 440 mm at f/1.75
to 3, with a half field of 28.8 to 0.715 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the design wavelength
  of 587.6 nm, first order. A negative C2 focuses. C2 of the patent is the same number.

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d15 | d25 |
|---|---|---|---|---|---|---|
| 1 | 10 | 1.75 | 28.8 | 3.42 | 177.13 | 7 |
| 2 | 257.23 | 1.75 | 1.2 | 116.95 | 20.68 | 49.92 |
| 3 | 440 | 3 | 0.715 | 122.43 | 1.17 | 63.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 367.172 | 5.5 | 1.717362 / 29.5 | element 1 |
| 2 | 177.622 | 0.2 | air |  |
| 3 | 177.027 | 20.66 | 1.43387 / 95.1 | element 2 |
| 4 | -789.822 | 0.3 | air |  |
| 5 | 175.986 | 19.46 | 1.43387 / 95.1 | element 3 |
| 6 | -17084.408 | 0.3 | air |  |
| 7 | 140.587 | 13.26 | 1.496999 / 81.5 | element 4 |
| 8 | 320.763 | d8 | air |  |
| 9 | -400.153 | 2 | 1.882997 / 40.8 | element 5 |
| 10 | 49.572 | 7.5 | air |  |
| 11 | -175.956 | 1.8 | 1.754998 / 52.3 | element 6 |
| 12 | 66.685 | 5.47 | air |  |
| 13 | -69.295 | 1.8 | 1.772499 / 49.6 | element 7 |
| 14 | 47.661 | 7.7 | 1.922864 / 21.3 | element 8 |
| 15 | -224.348 | d15 | air |  |
| 16 | 774.231 | 6.12 | 1.701536 / 41.2 | element 9 |
| 17 | -106.451 | 0.3 | air | asphere |
| 18 | 96.006 | 2.5 | 1.784723 / 25.7 | element 10 |
| 19 | 50.918 | 13.86 | 1.670029 / 47.2 | element 11 |
| 20 | -262.819 | 0.2 | air |  |
| 21 | 313.147 | 14.98 | 1.60342 / 38 | element 12 |
| 22 | -54.602 | 2.5 | 1.84666 / 23.8 | element 13 |
| 23 | 523.068 | 0.2 | air |  |
| 24 | 206.353 | 9.62 | 1.701536 / 41.2 | element 14 |
| 25 | -114.998 | d25 | air |  |
| 26 | infinity | 1.44 | air | stop |
| 27 | -43.145 | 1.8 | 1.785896 / 44.2 | element 15 |
| 28 | 20.613 | 4.37 | 1.805181 / 25.4 | element 16 |
| 29 | 57.648 | 6.58 | air |  |
| 30 | -27.058 | 1.6 | 1.729157 / 54.7 | element 17 |
| 31 | 31.702 | 12.34 | 1.60342 / 38 | element 18 |
| 32 | -27.06 | 25.36 | air |  |
| 33 | -480.705 | 7.6 | 1.51633 / 38 | element 19 |
| 34 | -36.58 | 0.2 | air |  |
| 35 | -350.545 | 1.98 | 1.804 / 46.6 | element 20 |
| 36 | 35.497 | 9 | 1.51633 / 64.1 | element 21 |
| 37 | -52.453 | 1.1 | air |  |
| 38 | -139.614 | 7.29 | 1.548141 / 45.8 | element 22 |
| 39 | -32.513 | 2.2 | 1.805181 / 25.4 | element 23 |
| 40 | -108.641 | 0.2 | air |  |
| 41 | 41.444 | 6.48 | 1.517417 / 52.4 | element 24 |
| 42 | -402.002 | 5 | air |  |
| 43 | infinity | 50 | 1.51633 / 64.1 |  |
| 44 | infinity | 13.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | 5.05886E-08 | 4.200354E-12 | 1.786641E-14 | -4.343274E-17 |

Diffractive surface:

| surface | C2 | C4 |
|---|---|---|
| 21 | -1.628406E-04 | 3.424814E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.04 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 257.23 | mm | 1.03 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 440 | mm | 1.76 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values** `f_1`, `f_2`, `f_3` (calculated 9.76662, 235.433 and 391.744 without the
  diffractive surface): they follow from the table only with the diffractive surface.
- The program had filed the coefficients of the diffractive surface as aspheric terms of another
  surface. With them on surface 21 the printed focal lengths and the image distance come out.
