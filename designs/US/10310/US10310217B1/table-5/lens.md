# Miniature camera lens, 6 elements, 4.441 mm, f/2.2

- lens: US10310217B1/table-5
- source: US10310217B1
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.441
- f_number: 2.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.441 mm at f/2.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.25 behind surface 1, as printed in the patent.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.928.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.683 | 0.57 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 15.284 | 0.061 | air | asphere |
| 3 | 8.652 | 0.317 | 1.6448 / 22.44 | element 2, asphere |
| 4 | 3.021 | 0.43 | air | asphere |
| 5 | -26.125 | 0.316 | 1.7130 / 53.87 | element 3, asphere |
| 6 | -6.746 | 0.319 | air | asphere |
| 7 | -5.576 | 0.453 | 1.6355 / 23.97 | element 4, asphere |
| 8 | -15.503 | 0.365 | air | asphere |
| 9 | 2.828 | 0.688 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -12.493 | 0.628 | air | asphere |
| 11 | -1.363 | 0.264 | 1.7410 / 52.64 | element 6, asphere |
| 12 | -5.997 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.139 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.27418 | 4.2636E-03 | 6.772E-03 | -3.0356E-02 | -1.8863E-04 | 6.836E-03 | 1.8902E-02 | -2.5459E-02 |
| 2 | 133.75 | -1.164E-01 | 1.2025E-01 | -4.5094E-02 | -5.2315E-02 | 8.429E-03 | 1.8529E-02 | -1.0427E-02 |
| 3 | 54.165 | -1.3919E-01 | 1.952E-01 | -6.4922E-02 | -3.8705E-02 | -1.3518E-03 | 1.5528E-02 | -2.2453E-06 |
| 4 | 4.8548 | -5.7478E-02 | 1.0032E-01 | -3.0572E-02 | 5.9229E-03 | -2.7945E-02 | 5.232E-02 | -2.6839E-02 |
| 5 | 0 | -1.0771E-01 | -1.93E-02 | -9.798E-03 | -2.1564E-02 | 5.0173E-02 | 5.0884E-03 | -6.8709E-03 |
| 6 | -5.2129 | -8.7043E-02 | -3.3346E-02 | 1.0391E-02 | 1.822E-02 | -1.1374E-02 | 4.6389E-03 | 1.8545E-03 |
| 7 | -105.6 | -1.0945E-01 | 7.621E-02 | -1.2376E-02 | -1.5576E-03 | 1.3808E-03 | -1.4252E-03 | 3.071E-04 |
| 8 | -155.16 | -1.117E-01 | 6.0512E-02 | -2.2359E-03 | -2.3313E-03 | -3.1169E-04 | 1.2938E-04 | 3.0102E-06 |
| 9 | -4.9235 | -6.4735E-02 | 4.5561E-03 | 9.9341E-05 | -9.7216E-04 | 5.9232E-04 | -1.891E-04 | 2.2679E-05 |
| 10 | 0 | 2.3797E-02 | -2.9803E-02 | 9.1113E-03 | -1.5548E-03 | 1.7146E-04 | -1.5435E-05 | 7.6461E-07 |
| 11 | -1.8283 | 2.0605E-02 | -1.5846E-02 | 5.8114E-03 | -9.9051E-04 | 8.9637E-05 | -4.2268E-06 | 8.3193E-08 |
| 12 | -5.0043 | 7.1192E-03 | -8.0453E-03 | 2.6527E-03 | -5.1372E-04 | 5.2487E-05 | -2.6785E-06 | 5.8482E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.441 | mm | 0.0178 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.
