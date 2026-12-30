# Miniature camera lens, 7 elements, 3.94 mm

- lens: US11493736B2/example-11
- source: US11493736B2
- example: Example 11, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.94
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 3.94 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 3.37.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1777 | air | 0 in the patent, stop |
| 2 | 1.7191 | 0.2988 | 1.54 / 55.7 | 1 in the patent, element 1, asphere |
| 3 | 1.5023 | 0.0895 | air | 2 in the patent, asphere |
| 4 | 1.6562 | 0.633 | 1.55 / 64.1 | 3 in the patent, element 2, asphere |
| 5 | 16.2904 | 0.0481 | air | 4 in the patent, asphere |
| 6 | 3.528 | 0.2907 | 1.67 / 20.4 | 5 in the patent, element 3, asphere |
| 7 | 2.4832 | 0.2904 | air | 6 in the patent, asphere |
| 8 | -8.6693 | 0.2912 | 1.54 / 55.7 | 7 in the patent, element 4, asphere |
| 9 | -8.8792 | 0.1869 | air | 8 in the patent, asphere |
| 10 | 4.3928 | 0.3276 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 6.5859 | 0.2941 | air | 10 in the patent, asphere |
| 12 | -13.7278 | 0.5338 | 1.55 / 64.1 | 11 in the patent, element 6, asphere |
| 13 | -14.4199 | 0.1076 | air | 12 in the patent, asphere |
| 14 | 1.8477 | 0.6596 | 1.54 / 55.7 | 13 in the patent, element 7, asphere |
| 15 | 1.2004 | 0.3183 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.4043 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -4.8782 | 7.3774E-02 | -5.9697E-02 | 0 | 0 | 0 | 0 |
| 3 | -0.6874 | -4.2085E-02 | -2.6776E-02 | -2.1192E-02 | -6.5579E-03 | 0 | 0 |
| 4 | -0.0672 | -6.7462E-03 | -3.1561E-03 | 9.9081E-03 | 0 | 0 | 0 |
| 5 | -64.6348 | -1.5073E-01 | 1.2189E-01 | 0 | 0 | 0 | 0 |
| 6 | -2.6361 | -1.6353E-01 | 5.5299E-02 | 0 | 0 | 0 | 0 |
| 7 | -1.8832 | -1.2448E-02 | -1.4065E-03 | 4.8013E-03 | 0 | 0 | 0 |
| 8 | -26.6579 | -5.972E-02 | 7.2738E-02 | 2.1479E-02 | -1.9119E-02 | 0 | 0 |
| 9 | 52.8105 | -1.6118E-01 | 1.2209E-01 | -2.5034E-02 | 2.335E-02 | 0 | 0 |
| 10 | -82.9027 | -9.2503E-03 | -1.5476E-01 | 1.1495E-01 | -2.9179E-02 | 0 | 0 |
| 11 | 11.4824 | 3.5935E-02 | -1.524E-01 | 7.282E-02 | -1.121E-02 | 0 | 0 |
| 12 | -85.3702 | 2.3336E-01 | -2.5163E-01 | 1.5797E-01 | -8.0497E-02 | 2.2857E-02 | -2.4587E-03 |
| 13 | 33.7538 | 5.2499E-02 | -1.4017E-02 | -1.6945E-02 | 6.8063E-03 | -7.3307E-04 | 1.0696E-05 |
| 14 | -8.6512 | -1.7444E-01 | 8.3611E-03 | 1.9796E-02 | -5.8624E-03 | 6.6684E-04 | -2.7883E-05 |
| 15 | -4.5073 | -8.3761E-02 | 1.3549E-02 | 7.1489E-04 | -6.2752E-04 | 8.2942E-05 | -3.5198E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.94 | mm | 0.0497 | printed | Example 11 in text.md |
| f_element1 | focal length of element 1 in air |  | -42.81 | mm | 0.342 | printed | Example 11 in text.md |
| f_element6 | focal length of element 6 in air |  | -720.09 | mm | 5.76 | printed | Example 11 in text.md |
| f_element2 | focal length of element 2 in air |  | 3.33 | mm | 0.0358 | printed | Example 11 in text.md |
| f_element7 | focal length of element 7 in air |  | -9.91 | mm | 0.0793 | printed | Example 11 in text.md |
| f_element3 | focal length of element 3 in air |  | -14.16 | mm | 0.113 | printed | Example 11 in text.md |
| f_element4 | focal length of element 4 in air |  | -1326.33 | mm | 10.6 | printed | Example 11 in text.md |
| f_element5 | focal length of element 5 in air |  | 18.68 | mm | 0.149 | printed | Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.0 %
  short (3.900 instead of 3.94 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 3.942 mm. The focal lengths of the elements differ for the same reason.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 3.9 mm and the patent prints 3.94. The indices are printed with two
  decimals only, which explains the difference; real rays focus sharply at the printed image plane.
  The tolerance of the expected value is wide enough for this.
