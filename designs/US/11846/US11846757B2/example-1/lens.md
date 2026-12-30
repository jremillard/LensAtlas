# Miniature camera lens, 6 elements, 6.08 mm

- lens: US11846757B2/example-1
- source: US11846757B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.08
- f_number: not given
- half_field_deg: 24.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 6.08 mm, with a half
field of 24.1 degrees.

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
- Half field: 24.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6178 | air | 0 in the patent, stop |
| 2 | 1.5523 | 0.96 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -18.0698 | 0.05 | air | 2 in the patent, asphere |
| 4 | 22.9399 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.9739 | 0.3404 | air | 4 in the patent, asphere |
| 6 | 4.1947 | 0.2393 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 2.5304 | 0.4015 | air | 6 in the patent, asphere |
| 8 | 286.4851 | 0.23 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 4.3026 | 0.0637 | air | 8 in the patent, asphere |
| 10 | 6.4623 | 0.2886 | 1.65 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | -37.1933 | 1.327 | air | 10 in the patent, asphere |
| 12 | -3.6274 | 0.5094 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 1000 | 0.2605 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.3995 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0781 | -3.3E-05 | -3.8E-04 | -1.32E-03 | 1.885E-03 | -1.12E-03 | 0 | 0 |
| 3 | -99 | -3.406E-02 | 1.6155E-01 | -1.7972E-01 | 9.0023E-02 | -1.741E-02 | 0 | 0 |
| 4 | 2.7268 | -7.306E-02 | 2.8158E-01 | -2.951E-01 | 1.4921E-01 | -3.013E-02 | 0 | 0 |
| 5 | 0.2266 | -2.607E-02 | 2.29E-01 | -2.1304E-01 | 2.0822E-01 | -1.024E-01 | 0 | 0 |
| 6 | 6.8529 | 3.4922E-02 | 1.0536E-01 | 3.0041E-02 | 3.8359E-02 | -2.373E-02 | 0 | 0 |
| 7 | -1.9287 | 4.9369E-02 | -4.38E-03 | 2.7969E-01 | -3.353E-01 | 3.126E-01 | 0 | 0 |
| 8 | -99 | -2.2039E-01 | -2.1E-01 | 1.1998E-01 | 1.8118E-01 | -2.3412E-01 | 0 | 0 |
| 9 | -31.7901 | -9.882E-02 | -2.5617E-01 | 4.0034E-01 | -2.4276E-01 | 5.741E-02 | 0 | 0 |
| 10 | 9.8273 | -2.354E-02 | 1.1236E-01 | -7.767E-02 | 2.0927E-02 | -2.14E-03 | 0 | 0 |
| 11 | -99 | -2.963E-02 | 1.7046E-01 | -1.0765E-01 | 2.7372E-02 | -2.65E-03 | 0 | 0 |
| 12 | -47.552 | -2.4012E-01 | 1.8785E-01 | -1.1397E-01 | 4.4626E-02 | -9.66E-03 | 1.082E-03 | -5.0674E-05 |
| 13 | 99 | -1.692E-01 | 8.613E-02 | -3.223E-02 | 4.179E-03 | 1.334E-03 | -5.7E-04 | 6.1371E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.08 | mm | 0.14 | printed | lens table of Example 1 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.66 | mm | 0.0213 | printed | lens table of Example 1 in text.md |
| f_element6 | focal length of element 6 in air |  | -6.61 | mm | 0.0529 | printed | lens table of Example 1 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.14 | mm | 0.0411 | printed | lens table of Example 1 in text.md |
| f_element3 | focal length of element 3 in air |  | -12.29 | mm | 0.0983 | printed | lens table of Example 1 in text.md |
| f_element4 | focal length of element 4 in air |  | -8 | mm | 0.064 | printed | lens table of Example 1 in text.md |
| f_element5 | focal length of element 5 in air |  | 8.56 | mm | 0.0685 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 5.975 mm and the patent prints 6.08. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
