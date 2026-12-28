# Miniature camera lens, 5 elements, 4 mm, f/2.2

- lens: US8934179B2/embodiment-4
- source: US8934179B2
- example: Embodiment 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 2.2
- half_field_deg: 35.54
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 4 mm at f/2.2, with a half field of 35.54 degrees.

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
- Half field: 35.536 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.225 | air | stop in the patent, stop |
| 2 | 1.714 | 0.617 | 1.535 / 56.16 | 1 in the patent, element 1, asphere |
| 3 | -7.181 | 0.023 | air | 2 in the patent, asphere |
| 4 | 7.867 | 0.28 | 1.635 / 23.91 | 3 in the patent, element 2, asphere |
| 5 | 1.864 | 0.377 | air | 4 in the patent, asphere |
| 6 | 6.208 | 0.436 | 1.535 / 56.16 | 5 in the patent, element 3, asphere |
| 7 | 7.014 | 0.278 | air | 6 in the patent, asphere |
| 8 | 6.053 | 0.55 | 1.535 / 56.16 | 7 in the patent, element 4, asphere |
| 9 | 50 | 0.263 | air | 8 in the patent, asphere |
| 10 | 2.227 | 0.84 | 1.535 / 56.16 | 9 in the patent, element 5, asphere |
| 11 | 1.456 | 0.3 | air | 10 in the patent, asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 | 11 in the patent |
| 13 | infinity | 0.55 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.66 | 3.944E-02 | -3.645E-02 | 5.301E-02 | -5.023E-02 | 0 | 0 | 0 |
| 3 | 0 | 1.223E-01 | -1.438E-01 | 5.707E-03 | 1.473E-02 | 0 | 0 | 0 |
| 4 | 0 | 4.176E-02 | 4.942E-02 | -1.905E-01 | 1.167E-01 | 1.13E-03 | 0 | 0 |
| 5 | -0.3348 | -9.291E-02 | 2.739E-01 | -3.065E-01 | 1.623E-01 | -1.734E-02 | 0 | 0 |
| 6 | 0 | -1.365E-01 | 8.053E-02 | 7.214E-03 | -4.762E-02 | 5.334E-02 | -1.668E-02 | 0 |
| 7 | -89.49 | -1.148E-01 | -3.033E-02 | 1.765E-03 | 2.057E-02 | 0 | 0 | 0 |
| 8 | -21.28 | 5.853E-02 | -9.973E-02 | -1.736E-02 | 1.296E-02 | 9.31E-04 | -1.363E-03 | 0 |
| 9 | 0 | -4.184E-02 | 9.287E-02 | -1.04E-01 | 4.104E-02 | -6.824E-03 | 0 | 0 |
| 10 | 0 | -3.015E-01 | 9.151E-02 | -4.778E-03 | -4.021E-03 | -6.595E-04 | 0 | 0 |
| 11 | -3.428 | -1.315E-01 | 5.033E-02 | -1.433E-02 | 2.562E-03 | -2.475E-04 | 4.77E-06 | 6.12E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.652 | mm | 0.0212 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.916 | mm | 0.0313 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 85.058 | mm | 0.68 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.825 | mm | 0.103 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.688 | mm | 0.102 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.536 deg | 2.856 | mm | 0.0571 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
