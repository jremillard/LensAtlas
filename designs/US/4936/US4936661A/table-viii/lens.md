# Zoom lens with short back focus, 8 elements, 35 to 127.6 mm, f/4.2 to 6.9

- lens: US4936661A/table-viii
- source: US4936661A
- example: Table VIII, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 35 to 127.6
- f_number: 4.2 to 6.9
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Opcon Associates, Inc. with a very short space behind the lens at the wide-angle end.
The two front groups move at different speeds. It has 8 elements and 2 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it. It lies in front of
  surface 1, the patent does not say how far.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6. The picture is 24 x 36 mm.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d3 | d8 | d13 |
|---|---|---|---|---|---|
| 1 | 35 | 4.2 | 10.65 | 12.15 | 8.2 |
| 2 | 50 | not given | 4.89 | 9.62 | 17.2 |
| 3 | 85 | not given | 0.45 | 5.88 | 40 |
| 4 | 127.6 | 6.9 | 0.18 | 2.92 | 72.7 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12163.8 | 3.5 | 1.5967 / 35.3 | element 1 |
| 2 | -31.182 | 1.18 | 1.7762 / 49.4 | element 2 |
| 3 | 67.051 | d3 | air |  |
| 4 | 20.026 | 3.5 | 1.6425 / 59.9 | element 3 |
| 5 | 80.382 | 0.4 | air | asphere |
| 6 | 66.167 | 1.27 | 1.855 / 23.6 | element 4 |
| 7 | 30.308 | 11.96 | 1.4891 / 70.2 | element 5 |
| 8 | -19.051 | d8 | air |  |
| 9 | -123.134 | 2.73 | 1.7444 / 52.4 | element 6, asphere |
| 10 | -189.053 | 4.99 | 1.855 / 23.6 | element 7 |
| 11 | -45.867 | 3.21 | air |  |
| 12 | -10.906 | 1 | 1.7762 / 49.4 | element 8 |
| 13 | -46.31 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 5 | 0 | 4.3696E-05 | 4.7824E-08 | 1.814E-09 | -4.7808E-12 | -7.6286E-14 | 6.8711E-16 |
| 9 | 0 | 4.7512E-05 | -8.3431E-08 | 1.1979E-08 | -1.8275E-10 | 1.503E-12 | -3.3165E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | Table VIII in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Table VIII in text.md |
| f_3 | focal length | position 3 | 85 | mm | 0.34 | printed | Table VIII in text.md |
| f_4 | focal length | position 4 | 127.6 | mm | 0.5104 | printed | Table VIII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1: the patent prints the refractive index 1.593 with the Abbe number 35.3. That is the
  d-line index of the glass FF5; its index at the e line, for which the table is made, is 1.5967.
  With 1.593 the focal lengths are 35.20, 50.40, 86.40 and 130.55 mm, with 1.5967 they are the
  printed ones (35.02, 49.97, 85.04, 127.61).
- Position 4: the patent prints 108.7 mm for the last space. The light comes together about 72.7 mm
  behind the lens; in the other positions the printed space is the best focus. Here 72.7 mm is used,
  the calculated best focus.
- The reissue patent USRE35775E prints 23263.8 for the first radius; the difference has no effect
  that could be seen.
- The patent gives refractive indices and Abbe numbers for the e line (546.1 nm).
- The stop is on the object side of the lens, the patent does not say where.
- F-numbers of positions 2 and 3 are not printed.
- The F-number of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
