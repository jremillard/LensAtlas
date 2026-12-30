# Miniature camera lens, 5 elements, 3.99 mm

- lens: US9304288B2/table-9
- source: US9304288B2
- example: TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.99
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens and
photographing apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 3.99 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | -2000.0 | 0.678 | 1.544 / 56.09 | element 1, asphere |
| 3 | -2.522 | 0.04 | air | asphere |
| 4 | 2.867 | 0.4 | 1.651 / 21.53 | element 2, asphere |
| 5 | 1.524 | 0.203 | air | asphere |
| 6 | 2.533 | 0.83 | 1.544 / 56.09 | element 3, asphere |
| 7 | 6.701 | 0.681 | air | asphere |
| 8 | -5.754 | 0.751 | 1.544 / 56.09 | element 4, asphere |
| 9 | -0.983 | 0.041 | air | asphere |
| 10 | 4.978 | 0.5 | 1.544 / 56.09 | element 5, asphere |
| 11 | 0.829 | 0.426 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.84 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1 | -6.4499E-02 | -9.3821E-04 | -4.2203E-03 | -4.2463E-04 | 0 | 0 |
| 3 | -1 | -1.0335E-02 | -9.5764E-03 | 0 | 0 | 0 | 0 |
| 4 | -1 | -2.5198E-02 | -3.7425E-03 | 3.5455E-03 | -2.7334E-03 | 0 | 0 |
| 5 | -1 | -8.402E-02 | -1.4339E-02 | 7.0059E-03 | -7.2815E-03 | 0 | 0 |
| 6 | -1 | 3.815E-03 | -1.6258E-02 | 1.1113E-02 | -3.9473E-03 | 0 | 0 |
| 7 | -1 | -1.7439E-02 | -1.5577E-02 | 0 | 0 | 0 | 0 |
| 8 | -1 | 2.2402E-02 | 5.7969E-03 | -4.3128E-02 | 2.8025E-02 | -1.0223E-02 | 0 |
| 9 | -6.7658 | -3.2961E-02 | 5.4978E-02 | -2.6799E-02 | 6.2984E-03 | -6.2531E-04 | 0 |
| 10 | -1 | -8.8498E-02 | 2.8903E-02 | -3.571E-03 | 1.3307E-04 | -8.3141E-06 | 0 |
| 11 | -6.4602 | -6.3348E-02 | 2.6823E-02 | -8.4636E-03 | 1.6536E-03 | -1.6991E-04 | 6.7061E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.99 | mm | 0.016 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
