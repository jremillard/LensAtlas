# Miniature camera lens, 3 elements, 2.82 mm, f/2.7

- lens: US9019630B2/example-6
- source: US9019630B2
- example: Example 6, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.82
- f_number: 2.7
- half_field_deg: 31.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Lens assembly of optical
imaging system". It has 3 elements and 6 aspheric surfaces. The focal length is 2.82 mm at f/2.7,
with a half field of 31.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.7 (focal length divided by entrance pupil diameter).
- Half field: 31.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.214 | 0.379 | 1.566 / 61.1 | element 1, asphere |
| 2 | 136.537 | -0.002 | air | asphere |
| 3 | infinity | 0.402 | air | stop |
| 4 | -0.828 | 0.24 | 1.633 / 23.4 | element 2, asphere |
| 5 | -1.130 | 0.664 | air | asphere |
| 6 | 1.712 | 0.54 | 1.650 / 21.4 | element 3, asphere |
| 7 | 1.342 | 0.3 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 9 | infinity | 0.421 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.5966 | 8.52E-02 | -1.7422E-01 | -1.5943E+00 | 3.8075E+00 | -8.3689E+00 | 0 |
| 2 | 50 | -2.685E-01 | -5.5916E-01 | 8.925E-01 | -5.6444E+00 | 9.2691E+00 | 0 |
| 4 | -0.92304 | -2.7793E-01 | 9.285E-01 | 8.0479E+00 | -2.8352E+01 | 3.1915E+01 | 0 |
| 5 | -2.431 | -2.3809E-01 | 1.1429E+00 | 2.301E+00 | -4.6121E+00 | 2.7556E+00 | 0 |
| 6 | -1.3464 | -3.6264E-01 | 1.5546E-01 | -2.2942E-02 | -4.967E-06 | -2.4323E-02 | 1.359E-02 |
| 7 | -5.9975 | -1.4843E-01 | 2.063E-02 | -4.6808E-03 | 1.1411E-02 | -9.18E-03 | 2.0862E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.82 | mm | 0.0113 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
