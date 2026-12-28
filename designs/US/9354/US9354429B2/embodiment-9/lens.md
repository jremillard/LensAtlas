# Miniature camera lens, 5 elements, 1.8 mm, f/2.2

- lens: US9354429B2/embodiment-9
- source: US9354429B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- f_number: 2.2
- half_field_deg: 44.34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Optical imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 1.8 mm at f/2.2, with a half field of 44.34
degrees.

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
- Half field: 44.34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.73 | 0.26 | 1.544 / 55.9 | element 1, asphere |
| 2 | -1.08 | 0.03 | air | asphere |
| 3 | 1.09 | 0.23 | 1.642 / 22 | element 2, stop, asphere |
| 4 | 0.76 | 0.09 | air | asphere |
| 5 | 2.84 | 0.46 | 1.544 / 55.9 | element 3, asphere |
| 6 | -1.04 | 0.36 | air | asphere |
| 7 | -0.37 | 0.23 | 1.642 / 22 | element 4, asphere |
| 8 | -0.58 | 0.03 | air | asphere |
| 9 | 0.85 | 0.42 | 1.533 / 55.7 | element 5, asphere |
| 10 | 1.14 | 0.18 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -20 | 1.0836E-01 | 1.4405E-01 | -7.5364E-01 | 2.188E+00 | -4.0707E+00 | 2.9671E+00 | 0 |
| 2 | -13.727 | 1.481E-01 | 1.435E-01 | -1.1941E+00 | 4.1335E+00 | -1.1916E+01 | 1.351E+01 | 4.9383E-01 |
| 3 | -4.2942 | -1.837E-01 | -7.5855E-01 | -2.1667E-01 | -6.8087E+00 | 2.4259E-01 | 0 | 0 |
| 4 | -8.3255 | 5.6281E-02 | -3.0736E-01 | -3.9477E+00 | -1.4035E+00 | 2.4371E+01 | -5.4615E-01 | 0 |
| 5 | 19.272 | -2.5246E-01 | 2.1415E+00 | -5.2349E+00 | -8.148E+00 | 4.1558E+01 | -5.4814E+01 | 0 |
| 6 | -9.9339 | -9.7004E-01 | 2.9384E+00 | -7.458E+00 | 1.2122E+01 | -6.6335E+00 | 0 | 0 |
| 7 | -2.7282 | -3.0726E-01 | 5.267E-01 | -1.3726E-01 | -9.7488E-01 | 1.7096E+00 | -6.7535E+00 | 0 |
| 8 | -3.7945 | -3.134E-01 | 6.8078E-01 | 1.2197E-01 | -2.2623E-01 | -3.7214E-01 | 7.2327E-01 | 0 |
| 9 | -0.86988 | -1.1221E+00 | 1.6467E+00 | -2.7323E+00 | 3.013E+00 | -1.8946E+00 | 5.0745E-01 | 0 |
| 10 | -10.496 | 9.5249E-02 | -6.3873E-01 | 8.6982E-01 | -6.8335E-01 | 2.8996E-01 | -5.3128E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.61 | mm | 0.0369 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.35 | mm | 0.0428 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.46 | mm | 0.0117 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.84 | mm | 0.0227 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.13 | mm | 0.033 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated -2.78387): radii printed to 2 decimals are too coarse
  (-2.84 vs -2.784).
- **Doubtful value** `f_element5` (calculated 4.16949): radii printed to 2 decimals are too coarse
  (4.13 vs 4.17).
