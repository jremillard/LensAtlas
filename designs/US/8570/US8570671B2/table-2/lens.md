# Camera lens, 7 elements, 16.11 mm, f/2.08

- lens: US8570671B2/table-2
- source: US8570671B2
- example: Table 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.11
- f_number: 2.08
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Single focus lens system and
photographing apparatus including the same". It has 7 elements. The focal length is 16.11 mm at
f/2.08.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number 2.08 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.664 | 1.2 | 1.60230 / 63.4 | element 1 |
| 2 | 8.458 | 2.55 | air |  |
| 3 | 16.596 | 1 | 1.60757 / 62.9 | element 2, conic |
| 4 | 10.613 | 4.63 | air |  |
| 5 | 37.026 | 2.74 | 1.90366 / 31.3 | element 3 |
| 6 | -57.551 | 0.1 | air |  |
| 7 | 14.100 | 1 | 1.84589 / 23.8 | element 4 |
| 8 | 10.552 | 3.41 | air |  |
| 9 | infinity | 1.6 | air | stop |
| 10 | 24.658 | 4.3 | 1.75552 / 52.2 | element 5 |
| 11 | -12.868 | 1.22 | air | conic |
| 12 | -23.779 | 0.7 | 1.78191 / 26.7 | element 6 |
| 13 | 18.049 | 2.01 | air |  |
| 14 | -292.390 | 3.24 | 1.62203 / 61.4 | element 7 |
| 15 | -12.888 | 19.92 | air |  |
| 16 | infinity | 2.92 | 1.51680 / 64.2 | filter or cover glass |
| 17 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | -3 |
| 11 | -1.59 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.11 | mm | 0.0644 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 9.8 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
