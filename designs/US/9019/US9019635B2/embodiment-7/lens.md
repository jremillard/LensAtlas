# Miniature camera lens, 6 elements, 4.69 mm, f/2.2

- lens: US9019635B2/embodiment-7
- source: US9019635B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.69
- f_number: 2.2
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens assembly
and optical imaging device". It has 6 elements and 12 aspheric surfaces. The focal length is 4.69 mm
at f/2.2, with a half field of 37.1 degrees.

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
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.691 | 0.712 | 1.544 / 55.9 | element 1, asphere |
| 2 | 136.205 | 0.03 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | -14.958 | 0.226 | 1.634 / 23.8 | element 2, asphere |
| 5 | 5.045 | 0.504 | air | asphere |
| 6 | -74.959 | 0.275 | 1.64 / 23.3 | element 3, asphere |
| 7 | -36.002 | 0.516 | air | asphere |
| 8 | -1.687 | 0.25 | 1.543 / 56.5 | element 4, asphere |
| 9 | -1.868 | 0.08 | air | asphere |
| 10 | 8.208 | 1.1 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.307 | 0.237 | air | asphere |
| 12 | -1.263 | 0.451 | 1.535 / 55.7 | element 6, asphere |
| 13 | 4.07 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.453 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.4093 | -7.8953E-03 | -1.9666E-03 | -2.6337E-04 | -1.4661E-02 | 1.6578E-02 | -9.2532E-03 |
| 2 | -30 | -2.7536E-02 | 4.1138E-02 | -1.4337E-02 | -3.7435E-02 | 3.569E-02 | -1.0374E-02 |
| 4 | -1.133 | -3.3415E-02 | 1.2801E-01 | -9.9483E-02 | 1.3631E-02 | 3.1229E-02 | -9.1951E-03 |
| 5 | -14.431 | 7.3484E-04 | 1.0456E-01 | -8.633E-02 | 3.4419E-02 | 7.5981E-03 | 3.6162E-03 |
| 6 | -1 | -1.5355E-01 | -3.3574E-02 | 6.1608E-04 | -4.4864E-04 | -1.9669E-02 | 1.6618E-02 |
| 7 | -1 | -1.0167E-01 | -3.259E-02 | 2.7856E-02 | -7.449E-03 | -6.0925E-03 | 7.0214E-03 |
| 8 | -0.90597 | 2.0206E-01 | -1.7001E-01 | 1.4244E-01 | -7.8214E-02 | 2.3375E-02 | -3.0672E-03 |
| 9 | -1.128 | 1.1144E-01 | -5.9298E-02 | 4.5122E-02 | -2.0651E-02 | 4.6702E-03 | -4.4968E-04 |
| 10 | -1 | -8.7042E-02 | 4.5795E-02 | -1.7405E-02 | 3.31E-03 | -1.0685E-04 | -2.7258E-05 |
| 11 | -2.6499 | -1.2594E-02 | -1.8675E-03 | 9.6591E-03 | -4.2979E-03 | 7.6693E-04 | -4.9771E-05 |
| 12 | -3.5593 | -5.9352E-03 | 6.8493E-03 | -9.7057E-04 | 2.0446E-05 | 6.0885E-06 | -3.8619E-07 |
| 13 | -4.7442 | -2.5965E-02 | 4.809E-03 | -8.283E-04 | 8.7227E-05 | -5.3517E-06 | 1.5544E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.69 | mm | 0.0188 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.14 | mm | 0.0251 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.92 | mm | 0.0474 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 107.97 | mm | 0.864 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -62.88 | mm | 0.503 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.16 | mm | 0.0173 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.75 | mm | 0.014 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
