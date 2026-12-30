# Miniature camera lens, 6 elements, 3.48 mm, f/2.4

- lens: US8743477B2/embodiment-3
- source: US8743477B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.48
- f_number: 2.4
- half_field_deg: 39.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical photographing lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.48 mm at f/2.4, with a
half field of 39.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.11 | air | stop |
| 2 | 2.132 | 0.328 | 1.57 / 57.5 | element 1, asphere |
| 3 | 1.94 | 0.077 | air | asphere |
| 4 | 1.182 | 0.312 | 1.57 / 57.5 | element 2, asphere |
| 5 | 1.625 | 0.207 | air | asphere |
| 6 | 4.486 | 0.544 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.669 | 0.156 | air | asphere |
| 8 | -0.908 | 0.371 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.677 | 0.076 | air | asphere |
| 10 | 4.921 | 0.788 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.042 | 0.164 | air | asphere |
| 12 | -4.213 | 0.352 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.229 | 0.8 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.414 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.42343 | -4.4917E-02 | 2.0406E-01 | -9.6045E-02 | -9.036E-01 | 1.84E+00 | -1.1799E+00 |
| 3 | -17.761 | -2.3813E-01 | 7.4364E-01 | -1.1701E+00 | 1.5988E-01 | 3.8972E-01 | -1.8065E-01 |
| 4 | -6.0404 | -1.945E-01 | 6.0458E-01 | -1.1631E+00 | -5.264E-01 | 2.952E+00 | -3.067E+00 |
| 5 | -2.9197 | -1.3452E-01 | 1.9684E-01 | -4.6227E-01 | 2.4408E-01 | -2.0902E-01 | 6.3386E-02 |
| 6 | -2.1551 | -1.302E-01 | -5.3444E-02 | -4.6658E-02 | -7.6409E-02 | 1.3139E-01 | -9.8318E-03 |
| 7 | 2.4569 | -1.553E-02 | -1.6069E-01 | 8.9064E-03 | -2.4298E-03 | 4.4767E-02 | -1.3558E-03 |
| 8 | -1.6157 | 4.1773E-01 | -6.1878E-01 | 7.8172E-01 | -6.3871E-01 | 3.3353E-01 | -9.7968E-02 |
| 9 | -2.3085 | 1.6131E-01 | -1.7089E-01 | 2.4154E-01 | -1.6706E-01 | 5.8113E-02 | -8.8904E-03 |
| 10 | -9.831 | -1.9951E-01 | 1.6315E-01 | -7.6948E-02 | 7.6165E-03 | 3.9238E-03 | -3.8076E-04 |
| 11 | -4.6649 | -3.8207E-02 | 3.9839E-03 | 7.6944E-02 | -5.5566E-02 | 1.488E-02 | -1.4083E-03 |
| 12 | -30 | -4.0856E-02 | 2.6904E-02 | -5.1778E-03 | 2.0291E-04 | 2.9184E-05 | -1.9508E-06 |
| 13 | -9.0658 | -5.8294E-02 | 1.9113E-02 | -4.9499E-03 | 7.5252E-04 | -4.9483E-05 | -6.9932E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.48 | mm | 0.0139 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
