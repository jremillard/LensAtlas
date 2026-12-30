# Miniature camera lens, 6 elements, 2.84 mm, f/2.5

- lens: US9013807B1/embodiment-5
- source: US9013807B1
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.84
- f_number: 2.5
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly,
imaging device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal length is
2.84 mm at f/2.5, with a half field of 40.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.946 | 0.384 | 1.544 / 55.9 | element 1, asphere |
| 2 | -1.637 | -0.078 | air | asphere |
| 3 | infinity | 0.103 | air | stop |
| 4 | -9.24 | 0.265 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.425 | 0.343 | air | asphere |
| 6 | 5.936 | 0.381 | 1.535 / 56.3 | element 3, asphere |
| 7 | 6.63 | 0.197 | air | asphere |
| 8 | -3 | 0.524 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.727 | 0.12 | air | asphere |
| 10 | -1.416 | 0.28 | 1.64 / 23.3 | element 5, asphere |
| 11 | -1.732 | 0.1 | air | asphere |
| 12 | 1.932 | 0.28 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.667 | 0.6 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.295 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -8.7502 | -8.7837E-02 | -1.4586E-01 | -7.4148E-02 | -2.2226E-01 | 6.7606E-01 | -9.0247E-01 |
| 2 | -16.907 | -4.8697E-02 | -2.202E-01 | 8.8589E-02 | -2.8603E-01 | 2.3588E-01 | 2.2982E-01 |
| 4 | -20 | 2.0725E-01 | -1.6768E-01 | 9.8324E-02 | -1.7203E-01 | 5.4971E-01 | -3.9286E-01 |
| 5 | -45.517 | -1.0836E-02 | 2.2593E-02 | 1.897E-01 | -4.9855E-01 | 5.6366E-01 | 1.1251E-01 |
| 6 | -10.669 | -3.8751E-01 | 2.787E-02 | 1.8825E-01 | -2.7223E-01 | 2.9962E-01 | 0 |
| 7 | -11.947 | -2.2305E-01 | -1.7012E-01 | 4.6161E-02 | -1.3169E-01 | 7.0192E-02 | 0 |
| 8 | 1.8182 | 3.3009E-02 | -5.6545E-02 | -3.1323E-01 | 3.1242E-01 | -1.2764E-01 | 6.201E-02 |
| 9 | -2.2685 | -1.0261E-02 | -4.1149E-02 | 2.6911E-02 | 2.3504E-02 | 1.9066E-02 | 0 |
| 10 | -6.3453 | 8.1742E-02 | -3.1512E-02 | -2.4047E-02 | 2.001E-03 | 3.483E-03 | 0 |
| 11 | -25.751 | -4.1044E-02 | 1.2077E-01 | -1.19E-01 | 6.3582E-02 | -1.8311E-02 | 2.1243E-03 |
| 12 | -1 | -3.0776E-01 | 7.73E-02 | 1.4285E-02 | -6.0844E-03 | -5.9161E-04 | 2.4098E-04 |
| 13 | -3.9569 | -1.4736E-01 | 5.9485E-02 | -1.5754E-02 | 1.6032E-03 | 6.9521E-05 | -2.0609E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.84 | mm | 0.0114 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
