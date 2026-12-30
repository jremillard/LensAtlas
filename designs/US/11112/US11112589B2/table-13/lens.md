# Miniature camera lens, 4 elements, 2.79 mm, f/1.99

- lens: US11112589B2/table-13
- source: US11112589B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.79
- f_number: 1.99
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 2.79 mm at f/1.99.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 700 from surface 1.
- Stop: surface 3.
- F-number 1.99 (focal length divided by entrance pupil diameter).
- Field: image heights up to 2.40.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4382 | 0.4401 | 1.53 / 55.8 | element 1, asphere |
| 2 | 5.3057 | 0.0491 | air | asphere |
| 3 | infinity | 0.5069 | air | stop |
| 4 | -4.6833 | 0.235 | 1.53 / 55.8 | element 2, asphere |
| 5 | -21.3314 | 0.2026 | air | asphere |
| 6 | -0.9023 | 0.4426 | 1.62 / 23.5 | element 3, asphere |
| 7 | -0.7002 | 0.035 | air | asphere |
| 8 | 1.8453 | 0.5176 | 1.62 / 23.5 | element 4, asphere |
| 9 | 1.1145 | 0.5568 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 11 | infinity | 0.775 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.3025 | 1.5643E-02 | -6.6412E-02 | 3.4933E-01 | -1.8155E+00 | 4.6126E+00 | -6.1251E+00 | 2.9083E+00 |
| 2 | 38.3358 | -2.2144E-02 | -1.0903E+00 | 8.58E+00 | -4.0149E+01 | 1.0045E+02 | -1.3113E+02 | 6.9759E+01 |
| 4 | 30.0204 | -2.8882E-01 | -2.0277E+00 | 1.4982E+01 | -7.1774E+01 | 1.9034E+02 | -2.6342E+02 | 1.4905E+02 |
| 5 | 99 | -1.8329E-01 | -3.4262E-01 | 3.1534E+00 | -1.2086E+01 | 2.3569E+01 | -2.5933E+01 | 1.2223E+01 |
| 6 | -0.687 | 3.832E-01 | 1.1536E-01 | -2.0929E+00 | 9.2979E+00 | -2.023E+01 | 1.9235E+01 | -6.4185E+00 |
| 7 | -4.6948 | -8.631E-01 | 2.275E+00 | -4.4435E+00 | 5.6282E+00 | -4.3352E+00 | 1.9913E+00 | -4.2489E-01 |
| 8 | -0.7539 | -2.0947E-01 | 1.4998E-01 | -1.4562E-01 | 1.0252E-01 | -4.1373E-02 | 8.591E-03 | -7.124E-04 |
| 9 | -9.9964 | -8.9843E-02 | 5.2557E-02 | -4.0914E-02 | 1.9341E-02 | -4.8819E-03 | 5.4653E-04 | -1.7023E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.024 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.531 for 1.53 / 55.8
  the focal length is 2.769 mm and the rays meet; with the printed ones it is 2.772 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10.
- The focal length printed next to the table is 2.79 mm; the table gives 2.772 mm (0.7 % off). The
  patent rounds the indices to two decimals.
