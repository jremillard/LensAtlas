# Miniature camera lens, 6 elements

- lens: US11360285B2/table-13
- source: US11360285B2
- example: Table 13, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.149
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system and camera module". It has 6 elements and 8 aspheric surfaces. The focal length is 1.149 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.791 | 0.796 | 1.7725 / 49.62 | element 1 |
| 2 | 2.843 | 1.579 | air |  |
| 3 | -36.789 | 0.442 | 1.5348 / 55.71 | element 2, asphere |
| 4 | 1.683 | 1.153 | air | asphere |
| 5 | -14.346 | 1.549 | 1.6612 / 20.35 | element 3, asphere |
| 6 | -2.985 | 0.868 | air | asphere |
| 7 | infinity | 0.611 | air | stop |
| 8 | 4.157 | 1.046 | 1.5348 / 55.71 | element 4, asphere |
| 9 | -1.556 | 0.1 | air | asphere |
| 10 | -1.73 | 0.4 | 1.6612 / 20.35 | element 5, asphere |
| 11 | 27.47 | 0.1 | air | asphere |
| 12 | 7.917 | 1.697 | 1.755 / 52.3 | element 6 |
| 13 | -3.258 | 0.1 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.17 |  |
| 15 | infinity | 2.107 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.1535E-02 | 2.62E-04 | -3.24E-04 | 2.5E-05 | 0 |
| 4 | 0 | 3.551E-03 | 1.6353E-02 | -1.5941E-02 | 1.4954E-02 | -4.295E-03 |
| 5 | 0 | -2.4366E-02 | 1.0204E-02 | -4.246E-03 | 2.4E-04 | 0 |
| 6 | 0 | -4.94E-04 | -7.07E-04 | 0 | 0 | 0 |
| 8 | 0 | 3.0207E-02 | -1.6653E-02 | 5.933E-03 | -2.546E-03 | 0 |
| 9 | 0 | 9.7523E-02 | -5.1311E-02 | 1.6708E-02 | 3.51E-04 | 0 |
| 10 | 0 | 5.9749E-02 | -3.8996E-02 | 1.1255E-02 | 1.721E-03 | 0 |
| 11 | 0 | 2.3319E-02 | 4.766E-03 | -9.66E-04 | -1.39E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 2.107 | mm | 0.023 | printed | last thickness of the lens table in text.md |
| f | focal length |  | 1.149 | mm | 0.0046 | printed | Table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 1.149 mm follows from the table.
