# Miniature camera lens, 6 elements, 6.08 mm

- lens: US11846757B2/example-9
- source: US11846757B2
- example: Example 9, in text.md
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
| 1 | infinity | -0.6159 | air | 0 in the patent, stop |
| 2 | 1.5546 | 0.96 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -18.1815 | 0.05 | air | 2 in the patent, asphere |
| 4 | 39.6703 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 3.2495 | 0.3454 | air | 4 in the patent, asphere |
| 6 | 4.7563 | 0.2342 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 2.7008 | 0.4355 | air | 6 in the patent, asphere |
| 8 | -8.1957 | 0.23 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -500 | 0.05 | air | 8 in the patent, asphere |
| 10 | 15.7404 | 0.2743 | 1.65 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | -33.9594 | 1.3429 | air | 10 in the patent, asphere |
| 12 | -3.4755 | 0.4878 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 1000 | 0.2605 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.3995 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0789 | -2.6E-05 | -2.5E-04 | -9.5E-04 | 1.219E-03 | -8.4E-04 | 0 | 0 |
| 3 | -44.5962 | -3.781E-02 | 1.7027E-01 | -1.8837E-01 | 9.4549E-02 | -1.849E-02 | 0 | 0 |
| 4 | 99 | -7.544E-02 | 2.9206E-01 | -3.0075E-01 | 1.4931E-01 | -3.055E-02 | 0 | 0 |
| 5 | 0.3427 | -3.008E-02 | 2.3667E-01 | -2.0426E-01 | 1.984E-01 | -1.0606E-01 | 0 | 0 |
| 6 | 6.8605 | 2.1194E-02 | 1.3444E-01 | 4.5304E-02 | -1.849E-02 | 5.188E-03 | 0 | 0 |
| 7 | -1.9295 | 4.3616E-02 | 7.365E-03 | 3.0956E-01 | -4.1171E-01 | 3.3889E-01 | 0 | 0 |
| 8 | 30.3232 | -1.1059E-01 | -3.4304E-01 | 2.1292E-01 | 1.2908E-01 | -2.4254E-01 | 0 | 0 |
| 9 | -99 | 8.186E-02 | -5.1165E-01 | 5.8069E-01 | -3.351E-01 | 8.4556E-02 | 0 | 0 |
| 10 | 74.9269 | 7.0254E-02 | -3.27E-03 | 1.902E-03 | -5.47E-03 | 1.151E-03 | 0 | 0 |
| 11 | -99 | -4.493E-02 | 1.7004E-01 | -9.419E-02 | 2.0392E-02 | -1.63E-03 | 0 | 0 |
| 12 | -19.4938 | -2.0637E-01 | 1.3025E-01 | -6.359E-02 | 1.7174E-02 | -6E-04 | -5.2E-04 | 6.4381E-05 |
| 13 | 99 | -1.8753E-01 | 1.0873E-01 | -5.055E-02 | 1.3022E-02 | -1.08E-03 | -2.3E-04 | 4.2285E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.08 | mm | 0.15 | printed | lens table of Example 9 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.67 | mm | 0.0214 | printed | lens table of Example 9 in text.md |
| f_element6 | focal length of element 6 in air |  | -6.34 | mm | 0.0507 | printed | lens table of Example 9 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.32 | mm | 0.0426 | printed | lens table of Example 9 in text.md |
| f_element3 | focal length of element 3 in air |  | -11.92 | mm | 0.0954 | printed | lens table of Example 9 in text.md |
| f_element4 | focal length of element 4 in air |  | -15.25 | mm | 0.122 | printed | lens table of Example 9 in text.md |
| f_element5 | focal length of element 5 in air |  | 16.71 | mm | 0.134 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 5.97 mm and the patent prints 6.08. The indices are printed with two
  decimals only, which explains the difference; real rays focus sharply at the printed image plane.
  The tolerance of the expected value is wide enough for this.
