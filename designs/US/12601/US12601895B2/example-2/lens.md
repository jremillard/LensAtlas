# Wide-angle lens, 7 elements, 4.444 mm

- lens: US12601895B2/example-2
- source: US12601895B2
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.444
- f_number: not given
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by MAXELL, LTD. from the patent "Imaging lens system and imaging device". It has 7
elements and 2 aspheric surfaces. The focal length is 4.444 mm, with a half field of 55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 55.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.745 | 1 | 1.7725 / 49.5 | element 1 |
| 2 | 3.158 | 0.726 | air |  |
| 3 | 3.869 | 2.814 | 1.72916 / 54.7 | element 2 |
| 4 | 2.672 | 1.133 | air |  |
| 5 | -11.73 | 3.299 | 1.82115 / 24.1 | element 3 |
| 6 | -5.251 | -0.259 | air |  |
| 7 | infinity | 0.337 | air | stop |
| 8 | 6.295 | 2.814 | 1.4971 / 81.6 | element 4 |
| 9 | -6.524 | 0.8 | 1.94595 / 18 | element 5 |
| 10 | 81.914 | 0.877 | air |  |
| 11 | 7.625 | 1.839 | 1.58313 / 59.5 | element 6 |
| 12 | -3.786 | 0.476 | air |  |
| 13 | 9.457 | 0.955 | 1.58313 / 59.5 | element 7, asphere |
| 14 | 3.773 | 0.45 | air | asphere |
| 15 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 16 | infinity | 2.931 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 13 | -13.164 | 1.9897E-03 | -3.8846E-03 | 7.7823E-05 | 7.09E-05 | 1.9909E-05 | -3.5866E-06 |
| 14 | -1.9984 | -5.9705E-03 | 1.3948E-03 | 5.5458E-04 | -2.7302E-04 | 4.1795E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.444 | mm | 0.0178 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
