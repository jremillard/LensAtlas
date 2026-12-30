# Miniature camera lens, 7 elements, 6.62 mm

- lens: US11914127B2/example-4
- source: US11914127B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.62
- f_number: not given
- half_field_deg: 43.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Camera apparatus". It has
7 elements and 14 aspheric surfaces. The focal length is 6.62 mm, with a half field of 43.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7151 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 43.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.3174 | 0.9364 | 1.546 / 56.11 | element 1, asphere |
| 2 | 10.9122 | 0.035 | air | asphere |
| 3 | 5.9148 | 0.31 | 1.678 / 19.25 | element 2, asphere |
| 4 | 3.2 | 0.3626 | air | asphere |
| 5 | 13.8233 | 0.31 | 1.678 / 19.25 | element 3, asphere |
| 6 | 18.8484 | 0.1978 | air | asphere |
| 7 | 91.6703 | 0.4959 | 1.546 / 56.11 | element 4, asphere |
| 8 | -29.8027 | 0.5164 | air | asphere |
| 9 | 19.1537 | 0.5123 | 1.645 / 23.49 | element 5, asphere |
| 10 | 7.7338 | 0.5163 | air | asphere |
| 11 | 5.3789 | 1.0456 | 1.546 / 56.11 | element 6, asphere |
| 12 | -9.6233 | 0.8366 | air | asphere |
| 13 | -3.0672 | 0.7016 | 1.536 / 55.74 | element 7, asphere |
| 14 | 8.9859 | 0.1797 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.17 |  |
| 16 | infinity | 0.4463 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0263 | -1.2372E-03 | 7.3054E-03 | -1.3673E-02 | 1.6459E-02 | -1.2807E-02 | 6.4084E-03 | -1.9944E-03 | 3.5053E-04 |
| 2 | 10.3469 | -3.0576E-03 | -1.6668E-04 | 2.3119E-02 | -4.9249E-02 | 5.21E-02 | -3.2199E-02 | 1.1754E-02 | -2.3498E-03 |
| 3 | 9.7151 | -1.2928E-02 | 9.4709E-04 | 3.0118E-02 | -6.6133E-02 | 7.3832E-02 | -4.8466E-02 | 1.8875E-02 | -4.0346E-03 |
| 4 | 2.3987 | -8.4167E-03 | -1.7363E-03 | 3.3134E-02 | -8.7209E-02 | 1.323E-01 | -1.2132E-01 | 6.6837E-02 | -2.0312E-02 |
| 5 | 90.9503 | -1.5335E-02 | 5.7235E-03 | -3.1593E-02 | 7.1237E-02 | -9.2544E-02 | 7.1662E-02 | -3.2295E-02 | 7.7706E-03 |
| 6 | -99 | -1.1271E-02 | -1.1075E-02 | 3.8446E-02 | -8.3728E-02 | 1.1228E-01 | -9.1443E-02 | 4.4544E-02 | -1.1809E-02 |
| 7 | -38.9435 | -1.8906E-02 | -2.3317E-02 | 5.9638E-02 | -1.0934E-01 | 1.2169E-01 | -8.3008E-02 | 3.3995E-02 | -7.5574E-03 |
| 8 | 79.3889 | -2.3027E-02 | -1.4783E-03 | 4.7335E-03 | -1.0278E-02 | 8.54E-03 | -3.763E-03 | 9.0962E-04 | -1.0174E-04 |
| 9 | 59.6526 | -5.1036E-02 | 1.9679E-02 | -1.0463E-02 | 3.5983E-03 | -1.0105E-03 | 1.9385E-04 | -1.3079E-05 | -1.0824E-06 |
| 10 | -1.7482 | -6.0065E-02 | 2.2206E-02 | -7.825E-03 | 1.9909E-03 | -3.9141E-04 | 6.6262E-05 | -8.27E-06 | 5.9736E-07 |
| 11 | 0.3838 | -2.6145E-02 | -5.8706E-04 | 1.7109E-03 | -8.0431E-04 | 1.9874E-04 | -2.9562E-05 | 2.677E-06 | -1.344E-07 |
| 12 | -9.1234 | -9.1447E-04 | -5.9431E-03 | 1.7182E-03 | -2.6968E-04 | 2.6043E-05 | -1.2043E-06 | -1.3067E-08 | 3.5055E-09 |
| 13 | -1.1463 | -2.3444E-02 | 2.5711E-03 | 6.2884E-04 | -1.5368E-04 | 1.4965E-05 | -8.1821E-07 | 2.6359E-08 | -4.6946E-10 |
| 14 | -28.1695 | -2.2134E-02 | 3.6695E-03 | -3.0028E-04 | 5.4853E-06 | 1.0764E-06 | -1.0642E-07 | 4.555E-09 | -9.6379E-11 |

| surface | A20 |
|---|---|
| 1 | -2.6732E-05 |
| 2 | 1.9811E-04 |
| 3 | 3.6429E-04 |
| 4 | 2.6311E-03 |
| 5 | -7.6699E-04 |
| 6 | 1.3013E-03 |
| 7 | 6.9403E-04 |
| 8 | 2.9338E-06 |
| 9 | 1.3434E-07 |
| 10 | -1.8039E-08 |
| 11 | 2.837E-09 |
| 12 | -9.5188E-11 |
| 13 | 3.578E-12 |
| 14 | 8.1094E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.62 | mm | 0.0265 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
