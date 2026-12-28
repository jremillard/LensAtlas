# Miniature camera lens, 5 elements, 3.37 mm, f/2.4

- lens: US9201217B2/embodiment-11
- source: US9201217B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.37
- f_number: 2.4
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Imaging optical lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.37 mm at f/2.4, with a half field
of 40.1 degrees.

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
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.5243 | 0.52 | 1.546 / 55.9 | element 1, asphere |
| 3 | -4.6 | 0.033 | air | asphere |
| 4 | -3.0806 | 0.28 | 1.584 / 30.1 | element 2, asphere |
| 5 | 28.9911 | 0.24 | air | asphere |
| 6 | -47.8724 | 0.28 | 1.633 / 23.6 | element 3, asphere |
| 7 | 4.6105 | 0.17 | air | asphere |
| 8 | -4.8489 | 1 | 1.546 / 55.9 | element 4, asphere |
| 9 | -0.7867 | 0.58 | air | asphere |
| 10 | -0.5814 | 0.58 | 1.546 / 55.9 | element 5, asphere |
| 11 | -1.9108 | 0.1 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64 |  |
| 13 | infinity | 0.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.4549 | 7.6413E-02 | -3.4373E-02 | -5.5263E-02 | 7.04E-02 | -3.6315E-01 | 1.6045E-01 | 0 |
| 3 | -90 | -3.5832E-02 | 2.0348E-01 | -6.5808E-01 | 5.9056E-01 | -2.4534E-01 | 1.1568E-01 | 0 |
| 4 | -37.7122 | 2.086E-02 | 3.4524E-01 | -7.7541E-01 | 6.1952E-01 | 4.1722E-01 | -4.0215E-01 | 0 |
| 5 | 90 | -9.0358E-02 | 9.8685E-02 | -3.9379E-01 | 4.3136E-01 | -5.4791E-01 | 1.2179E-01 | 0 |
| 6 | 90 | -6.7089E-01 | 2.2219E-01 | -6.3976E-02 | -1.3495E+00 | 2.2596E+00 | -9.1512E-01 | 0 |
| 7 | -40.6081 | -4.9191E-01 | 6.5081E-01 | -2.9957E-01 | -1.6327E-01 | 1.1289E-01 | 8.0987E-02 | 0 |
| 8 | 9.5874 | -2.0214E-01 | 2.5223E-01 | 4.3955E-01 | -4.2259E-01 | -1.378E+00 | 2.2143E+00 | -9.823062E-01 |
| 9 | -2.5706 | -1.8374E-01 | 1.4802E-01 | -6.0734E-02 | 3.3157E-02 | -9.3996E-03 | -1.081E-02 | 2.598355E-03 |
| 10 | -3.4503 | 1.3685E-01 | -2.531E-03 | -1.5178E-01 | 1.0973E-01 | -3.1688E-03 | -2.8247E-02 | 1.1931E-02 |
| 11 | -31.4395 | 1.9479E-01 | -1.4606E-01 | 5.1308E-02 | -8.9341E-03 | 2.7709E-04 | 1.4795E-04 | -2.2012E-05 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | -1.513E-03 |
| 11 | 9.97E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.37 | mm | 0.0135 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.153 | mm | 0.0172 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.762 | mm | 0.0381 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.5474 | mm | 0.0524 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.5762 | mm | 0.0126 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.7963 | mm | 0.0144 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated -6.63001): printed fe3 does not follow from the
  printed radii and index 1.633 (table gives -6.630; an index near 1.641 would fit).
