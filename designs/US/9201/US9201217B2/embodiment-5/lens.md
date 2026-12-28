# Miniature camera lens, 5 elements, 3.33 mm, f/2.4

- lens: US9201217B2/embodiment-5
- source: US9201217B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- f_number: 2.4
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Imaging optical lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.33 mm at f/2.4, with a half field
of 40.2 degrees.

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
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.18 | air | stop |
| 2 | 1.3431 | 0.51 | 1.535 / 55.7 | element 1, asphere |
| 3 | 37.1 | 0.065 | air | asphere |
| 4 | -21.4947 | 0.28 | 1.633 / 23.6 | element 2, asphere |
| 5 | 3.1377 | 0.21 | air | asphere |
| 6 | 5.1662 | 0.39 | 1.535 / 55.7 | element 3, asphere |
| 7 | 24.8864 | 0.42 | air | asphere |
| 8 | -6.1519 | 0.68 | 1.546 / 55.9 | element 4, asphere |
| 9 | -0.9092 | 0.4 | air | asphere |
| 10 | -0.6065 | 0.28 | 1.535 / 55.7 | element 5, asphere |
| 11 | -2.968 | 0.03 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64 |  |
| 13 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.3221 | 1.0457E-02 | 1.5103E-02 | -8.6607E-02 | 1.1877E-01 | -1.4852E-01 | -2.1514E-01 | 0 |
| 3 | -38.7637 | -1.1844E-01 | 3.0807E-01 | -6.8623E-01 | 1.7475E-01 | -5.8345E-01 | 1.0141E+00 | 0 |
| 4 | -44.4437 | -1.1362E-01 | 5.4008E-01 | -9.0229E-01 | 1.0742E-01 | 8.5155E-02 | 7.2991E-01 | 0 |
| 5 | -54.1382 | 1.2371E-01 | 1.6679E-01 | -3.2318E-01 | 4.8461E-01 | -4.0608E-01 | 3.2814E-01 | 0 |
| 6 | -90 | -1.9432E-01 | 4.7648E-03 | 3.1767E-01 | -1.5328E+00 | 2.3172E+00 | -1.1325E+00 | 0 |
| 7 | 90 | -2.328E-01 | 1.5003E-01 | -2.1176E-01 | -2.4079E-02 | 1.8928E-01 | -4.5146E-02 | 0 |
| 8 | 17.1722 | -2.8098E-01 | 8.607E-02 | 2.1992E-01 | -2.5621E-01 | -1.4822E-01 | 3.6853E-01 | -1.503961E-01 |
| 9 | -0.9195 | -1.3284E-03 | 1.1439E-01 | -5.9667E-02 | 2.1597E-02 | 7.5569E-04 | -5.3271E-04 | -8.901E-04 |
| 10 | -1.9974 | 3.1175E-01 | -1.5972E-01 | -8.8656E-02 | 1.0295E-01 | -5.0785E-03 | -2.8295E-02 | 1.2446E-02 |
| 11 | -90 | 1.8638E-01 | -1.6682E-01 | 6.1792E-02 | -1.0605E-02 | 1.1111E-04 | 1.9228E-04 | -1.6506E-05 |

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
| 10 | -1.6435E-03 |
| 11 | -2.69E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.5801 | mm | 0.0206 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.2528 | mm | 0.034 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.0482 | mm | 0.0964 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.8614 | mm | 0.0149 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.4808 | mm | 0.0118 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -4.30649): printed fe2 does not follow from the
  printed radii and index 1.633 (table gives -4.306; an index near 1.641 would fit).
