# Zoom lens, 7 elements, 5.815 to 17.416 mm

- lens: US7023623B2/table-1
- source: US7023623B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.815 to 17.416
- f_number: not given
- half_field_deg: 32.85 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and electronic
still camera using the same". It has 7 elements and 3 aspheric surfaces. The focal length is 5.815
to 17.416 mm, with a half field of 32.85 to 11.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.815 | not given | 32.85 | 14.738 | 3.992 | 2.812 | 1.130343 |
| 2 | 10.067 | not given | 19.8 | 6.884 | 10.664 | 1.508 | 1.113052 |
| 3 | 17.416 | not given | 11.6 | 1.3 | 18.939 | 1.304 | 1.095567 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 220.428 | 1.5 | 1.75016 / 45.1 | element 1 |
| 2 | 5.89 | 2.999 | air | asphere |
| 3 | 12.359 | 1.63 | 1.84666 / 23.9 | element 2 |
| 4 | 31.007 | d4 | air | stop |
| 5 | infinity | 0.9 | air |  |
| 6 | 6.43 | 1.68 | 1.80431 / 40.9 | element 3, asphere |
| 7 | 130.545 | 0.237 | air |  |
| 8 | 10.586 | 1.7 | 1.62299 / 58.1 | element 4 |
| 9 | -96.073 | 0.7 | 1.84666 / 23.8 | element 5 |
| 10 | 4.534 | 0.688 | air |  |
| 11 | 49.92 | 1.2 | 1.8061 / 40.7 | element 6 |
| 12 | -23.629 | d12 | air |  |
| 13 | 14.222 | 1.9 | 1.51459 / 62.6 | element 7 |
| 14 | -38.157 | d14 | air | asphere |
| 15 | infinity | 2.3 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.796896 | 1.25832E-06 | 1.19237E-06 | -5.76048E-08 | 1.06614E-09 |
| 6 | -0.144654 | -2.20926E-04 | -4.46557E-06 | 1.48953E-07 | -1.17063E-08 |
| 14 | 0 | 1.69331E-04 | -1.68788E-05 | 6.28843E-07 | -8.52576E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.815 | mm | 0.0233 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 10.067 | mm | 0.0403 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 17.416 | mm | 0.0697 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
