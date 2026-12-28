# Wide-angle lens, 6 elements, 1.4 mm, f/2.05

- lens: US10215962B2/embodiment-4
- source: US10215962B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.4
- f_number: 2.05
- half_field_deg: 94.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.4 mm at f/2.05, with a half field of 94.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 94.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.463 | 0.8 | 1.545 / 56 | element 1, asphere |
| 2 | 0.815 | 2.374 | air | asphere |
| 3 | -26.833 | 0.749 | 1.66 / 20.4 | element 2, asphere |
| 4 | -5.89 | 0.05 | air | asphere |
| 5 | infinity | 0.204 | air |  |
| 6 | -3.303 | 1.5 | 1.639 / 23.3 | element 3, asphere |
| 7 | -2.243 | -0.006 | air | asphere |
| 8 | infinity | 0.356 | air | stop |
| 9 | 5.201 | 1.432 | 1.544 / 55.9 | element 4, asphere |
| 10 | -1.535 | 0.035 | air | asphere |
| 11 | -1.266 | 0.62 | 1.66 / 20.4 | element 5, asphere |
| 12 | 25.046 | 0.15 | air | asphere |
| 13 | 2.157 | 2.176 | 1.544 / 55.9 | element 6, asphere |
| 14 | -3.797 | 1.246 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.8736 | -4.7146E-03 | 3.3907E-04 | -9.5116E-06 | 1.0422E-07 | 0 | 0 | 0 |
| 2 | -0.91801 | -2.6488E-02 | 3.2562E-02 | -6.7394E-03 | 0 | 0 | 0 | 0 |
| 3 | 89.596 | -1.2658E-02 | -8.5867E-03 | -7.3992E-03 | 7.6975E-03 | -1.5071E-03 | -5.2374E-06 | 0 |
| 4 | 8.3391 | 2.45E-02 | -3.4147E-02 | 4.3018E-02 | -2.6934E-02 | 1.1437E-02 | -7.1921E-04 | 0 |
| 6 | -26.244 | -6.4706E-02 | 5.3289E-02 | -4.1596E-02 | 2.2502E-02 | -4.7925E-03 | 0 | 0 |
| 7 | -10.475 | -1.2246E-01 | 9.0189E-02 | -6.7992E-02 | 3.4367E-02 | -8.3083E-03 | 0 | 0 |
| 9 | -90 | 4.0963E-02 | -9.8558E-02 | 1.2436E-01 | -9.4363E-02 | 2.6383E-02 | 0 | 0 |
| 10 | -0.40604 | -2.1903E-01 | 4.2002E-01 | -3.4762E-01 | 1.4409E-01 | -3.1877E-02 | 3.5383E-03 | 0 |
| 11 | -1.4078 | -4.0417E-02 | 1.2412E-01 | -6.7173E-02 | -3.3424E-02 | 3.2562E-02 | -6.0734E-03 | 0 |
| 12 | -0.44458 | 8.1279E-02 | -9.2612E-02 | 6.5745E-02 | -3.2902E-02 | 1.0154E-02 | -1.7104E-03 | 1.2069E-04 |
| 13 | -8.1556 | 5.3096E-03 | -4.7938E-03 | 4.7E-03 | -2.0868E-03 | 4.8696E-04 | -5.9052E-05 | 2.9494E-06 |
| 14 | -10.187 | -5.1215E-02 | 2.2508E-02 | -7.7098E-03 | 2.2049E-03 | -3.6718E-04 | 2.9234E-05 | -8.2311E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.4 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.7 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 11.28 | mm | 0.0902 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.05 | mm | 0.0564 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.36 | mm | 0.0189 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.81 | mm | 0.0145 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.9 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
