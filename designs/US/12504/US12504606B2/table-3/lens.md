# Telephoto lens, 5 elements, 30.9 mm, f/4.4

- lens: US12504606B2/table-3
- source: US12504606B2
- example: Table 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.9
- f_number: 4.4
- half_field_deg: 5.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electronics Co., Ltd. from the patent "Lens assembly and electronic
apparatus including the same". It has 5 elements and 5 aspheric surfaces. The focal length is 30.9
mm at f/4.4, with a half field of 5.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 4.4 (focal length divided by entrance pupil diameter).
- Half field: 5.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.388 | 2.3 | 1.5348 / 55.71 | element 1, asphere |
| 2 | -12.916 | 0.05 | air | asphere |
| 3 | -16.737 | 1.33 | 1.61444 / 25.94 | element 2 |
| 4 | 8.254 | 1.567 | air | asphere |
| 5 | 8.605 | 1.522 | 1.65037 / 21.52 | element 3, asphere |
| 6 | -8.592 | 0.05 | air |  |
| 7 | -12.452 | 0.767 | 1.63492 / 23.89 | element 4, asphere |
| 8 | 8.497 | 0.23 | air |  |
| 9 | 51.891 | 0.8 | 1.5441 / 56.09 | element 5 |
| 10 | 10.245 | 17 | air |  |
| 11 | infinity | 0.11 | 1.5168 / 64.17 | filter or cover glass |
| 12 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.32294 | 1.994264E-04 | 9.286518E-06 | 6.398143E-07 | -2.944503E-08 | 3.597162E-09 | -1.152636E-10 |
| 2 | 0 | 5.995384E-04 | 6.859981E-06 | -8.969488E-07 | 2.089469E-08 | -7.893727E-10 | 0 |
| 4 | 0 | -1.716042E-04 | -2.291262E-06 | -6.444615E-07 | 3.968568E-07 | 0 | 0 |
| 5 | -0.05493 | -4.182969E-04 | 1.154593E-05 | -1.078649E-05 | 9.431159E-07 | -1.446364E-08 | 0 |
| 7 | -4.64603 | -7.435703E-04 | -2.272012E-05 | 1.108718E-05 | -5.754344E-07 | -6.978795E-08 | 5.652417E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.9 | mm | 0.124 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
