# Miniature camera lens, 6 elements, 4.122 mm, f/2.2

- lens: US10310218B1/table-1
- source: US10310218B1
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.122
- f_number: 2.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.122 mm at f/2.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2 behind surface 1, as printed in the patent.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.928.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.779 | 0.472 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 5.953 | 0.066 | air | asphere |
| 3 | 7.026 | 0.356 | 1.7174 / 29.52 | element 2, asphere |
| 4 | 3.296 | 0.297 | air | asphere |
| 5 | 19.301 | 0.479 | 1.7130 / 53.87 | element 3, asphere |
| 6 | -4.380 | 0.205 | air | asphere |
| 7 | -3.653 | 0.55 | 1.6355 / 23.97 | element 4, asphere |
| 8 | -15.587 | 0.37 | air | asphere |
| 9 | 2.657 | 0.571 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -35.504 | 0.853 | air | asphere |
| 11 | -1.303 | 0.198 | 1.5352 / 56.12 | element 6, asphere |
| 12 | -11.032 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.139 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.19764 | 1.0728E-02 | -2.2647E-03 | -2.6175E-03 | 1.5602E-02 | -2.2161E-03 | 4.5575E-03 | -1.5246E-02 |
| 2 | 15.814 | -1.4198E-01 | 1.2193E-01 | -1.5866E-02 | -3.5931E-02 | -1.3847E-02 | -1.8019E-02 | 1.6854E-03 |
| 3 | 24.827 | -1.5869E-01 | 1.6817E-01 | -6.3802E-02 | -3.198E-02 | -1.2193E-03 | 6.6633E-04 | -1.2362E-02 |
| 4 | 5.1708 | -5.0427E-02 | 7.9203E-02 | -2.907E-02 | 1.245E-02 | -3.8371E-02 | 4.0887E-02 | -1.4786E-02 |
| 5 | 0 | -4.2402E-02 | -5.8674E-03 | -1.0941E-02 | -1.8316E-02 | 2.2932E-02 | -2.7295E-02 | 1.7164E-02 |
| 6 | 1.2708 | -6.9713E-02 | -1.5588E-02 | -9.7444E-04 | 9.2995E-04 | -1.323E-02 | 9.3003E-03 | -3.159E-03 |
| 7 | -13.929 | -1.3072E-01 | 7.3913E-02 | -1.1027E-02 | 1.0009E-04 | 1.8818E-03 | -1.7139E-03 | 2.9374E-05 |
| 8 | -113.84 | -1.1947E-01 | 6.0322E-02 | -1.1052E-03 | -2.1343E-03 | -3.2283E-04 | 1.1211E-04 | -9.1206E-07 |
| 9 | -2.095 | -6.364E-02 | 1.2537E-03 | -3.298E-04 | -9.4593E-04 | 5.7364E-04 | -1.9462E-04 | 2.2689E-05 |
| 10 | -1000.5 | 3.8359E-02 | -3.2008E-02 | 8.9669E-03 | -1.5552E-03 | 1.7781E-04 | -1.5839E-05 | 8.6971E-07 |
| 11 | -1.7115 | 2.2488E-02 | -1.5631E-02 | 5.8276E-03 | -9.8877E-04 | 8.9824E-05 | -4.2308E-06 | 7.5845E-08 |
| 12 | -127.93 | 5.5425E-03 | -8.2944E-03 | 2.6517E-03 | -5.1161E-04 | 5.2719E-05 | -2.6618E-06 | 5.8151E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.122 | mm | 0.0165 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.
