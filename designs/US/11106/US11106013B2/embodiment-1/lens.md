# Miniature camera lens, 6 elements, 3.871 mm, f/1.73

- lens: US11106013B2/embodiment-1
- source: US11106013B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.871
- f_number: 1.73
- half_field_deg: 36.47
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Imaging optical lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.871 mm at f/1.73, with a half
field of 36.47 degrees.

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
- Half field: 36.4705 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.495 | air | stop in the patent, stop |
| 2 | 1.505 | 0.793 | 1.53 / 74.87 | 1 in the patent, element 1, asphere |
| 3 | 5.421 | 0.094 | air | 2 in the patent, asphere |
| 4 | 4.858 | 0.232 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 3.187 | 0.281 | air | 4 in the patent, asphere |
| 6 | -294.924 | 0.43 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | -272.237 | 0.087 | air | 6 in the patent, asphere |
| 8 | 14.013 | 0.353 | 1.615 / 25.92 | 7 in the patent, element 4, asphere |
| 9 | 6.876 | 0.235 | air | 8 in the patent, asphere |
| 10 | 5.118 | 0.677 | 1.5445 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | -1.62 | 0.146 | air | 10 in the patent, asphere |
| 12 | -5.258 | 0.402 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.319 | 0.527 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.284 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.2603 | -1.5823E-03 | 9.1045E-02 | -2.6429E-01 | 4.6267E-01 | -4.4896E-01 | 2.3051E-01 | -4.8563E-02 |
| 3 | 17.7442 | -4.5632E-02 | -9.7414E-02 | 3.8735E-01 | -6.7211E-01 | 6.2629E-01 | -3.0279E-01 | 5.5646E-02 |
| 4 | 10.1909 | -1.3416E-01 | 6.6992E-02 | 1.0265E-01 | -2.4258E-01 | 2.7285E-01 | -1.6126E-01 | 3.749E-02 |
| 5 | 9.0452 | -1.3008E-01 | 1.4967E-01 | -4.3924E-01 | 1.1866E+00 | -1.8429E+00 | 1.4777E+00 | -4.8489E-01 |
| 6 | 499.7631 | -1.065E-01 | 1.2813E-01 | -7.5782E-01 | 1.6672E+00 | -2.045E+00 | 1.3047E+00 | -3.2658E-01 |
| 7 | 499.9886 | -1.6498E-01 | -1.0441E-01 | 9.5002E-01 | -2.7855E+00 | 3.8269E+00 | -2.5369E+00 | 6.5881E-01 |
| 8 | -198.0002 | -2.343E-01 | -1.8075E-03 | 7.2829E-01 | -1.7738E+00 | 2.0133E+00 | -1.1093E+00 | 2.323E-01 |
| 9 | 10.0976 | -2.4798E-01 | 1.6629E-01 | -8.1908E-02 | 2.7925E-02 | 1.1594E-02 | -1.3845E-02 | 3.1103E-03 |
| 10 | -22.6983 | 1.2054E-02 | -8.0792E-02 | 5.2095E-02 | -3.4049E-02 | 1.122E-02 | -1.8162E-03 | 2.389E-04 |
| 11 | -10.1364 | 1.0265E-01 | -4.402E-02 | -6.5761E-03 | 6.3655E-03 | -1.3926E-03 | 1.1962E-04 | -2.4762E-06 |
| 12 | -1.6976 | -1.4917E-01 | 8.7889E-02 | -2.5964E-02 | 6.4946E-03 | -1.3922E-03 | 1.8707E-04 | -1.075E-05 |
| 13 | -10.0217 | -1.2058E-01 | 6.733E-02 | -2.8106E-02 | 7.3096E-03 | -1.1408E-03 | 1.0151E-04 | -4.0217E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.871 | mm | 0.0155 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.662 | mm | 0.0293 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.664 | mm | 0.117 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6429.097 | mm | 51.4 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -22.174 | mm | 0.177 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.334 | mm | 0.0187 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.921 | mm | 0.0154 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element2` (calculated -14.8283), `f_element4` (calculated -22.3735):
  printed value about 1% off what the rounded table gives.
