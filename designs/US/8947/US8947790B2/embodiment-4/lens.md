# Miniature camera lens, 5 elements, 3.66 mm, f/2.05

- lens: US8947790B2/embodiment-4
- source: US8947790B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.66
- f_number: 2.05
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.66 mm at f/2.05, with a half field of
38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.322 | air | stop |
| 2 | 1.424 | 0.457 | 1.572 / 56.5 | element 1, asphere |
| 3 | 2.2 | 0.044 | air | asphere |
| 4 | 1.705 | 0.244 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.832 | 0.518 | air | asphere |
| 6 | -5.434 | 0.378 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.536 | 0.487 | air | asphere |
| 8 | 18.942 | 0.282 | 1.639 / 23.5 | element 4, asphere |
| 9 | 7.859 | 0.184 | air | asphere |
| 10 | 1.727 | 0.837 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.367 | 0.4 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.366 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.028479 | -8.1841E-03 | 9.9546E-02 | -2.3576E-01 | 3.2495E-01 | -1.9965E-01 | 4.0298E-02 | 7.1664E-03 |
| 3 | -30 | -1.0481E-01 | -1.1432E-01 | 8.0771E-01 | -1.3801E+00 | 1.2194E+00 | -4.8656E-01 | -8.0148E-03 |
| 4 | -9.3291 | -2.4529E-01 | 5.249E-02 | 7.0136E-01 | -1.1822E+00 | 9.5751E-01 | -3.959E-01 | -1.3886E-02 |
| 5 | -1.5528 | -5.3452E-02 | -3.1819E-03 | 3.1605E-01 | -4.234E-02 | -3.1329E-01 | 3.0965E-01 | -4.5099E-02 |
| 6 | -0.79225 | -9.7504E-02 | -2.069E-01 | -1.7152E-01 | 2.0897E+00 | -5.0448E+00 | 5.2751E+00 | -1.9254E+00 |
| 7 | -14.888 | -1.1243E-01 | -8.0189E-02 | -5.6278E-01 | 1.9203E+00 | -2.6585E+00 | 1.7441E+00 | -4.1766E-01 |
| 8 | -2.5971 | 3.3493E-01 | -6.1619E-01 | 5.8315E-01 | -3.9327E-01 | 1.5498E-01 | -3.0651E-02 | 2.3607E-03 |
| 9 | -6.1354 | 1.4094E-01 | -1.8482E-01 | 9.2334E-02 | -3.7962E-02 | 1.2217E-02 | -2.1742E-03 | 1.5016E-04 |
| 10 | -3.957 | -3.2816E-01 | 2.014E-01 | -7.2049E-02 | 1.6719E-02 | -2.4306E-03 | 1.9968E-04 | -7.0451E-06 |
| 11 | -4.1153 | -1.5222E-01 | 8.4598E-02 | -3.8379E-02 | 1.1309E-02 | -1.9639E-03 | 1.7957E-04 | -6.5937E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.66 | mm | 0.0146 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.81 | mm | 0.0465 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 22 | mm | 0.176 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 17.38 | mm | 0.139 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -21.23 | mm | 0.17 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -64.45 | mm | 0.516 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
