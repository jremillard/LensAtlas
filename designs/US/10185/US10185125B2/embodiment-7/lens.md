# Miniature camera lens, 5 elements, 3.42 mm, f/1.85

- lens: US10185125B2/embodiment-7
- source: US10185125B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.42
- f_number: 1.85
- half_field_deg: 42.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
system, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 3.42 mm at f/1.85, with a half field of 42.6 degrees.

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
- Half field: 42.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.52 | 0.475 | 1.545 / 56.1 | element 1, asphere |
| 2 | 4.501 | 0.071 | air | asphere |
| 3 | infinity | 0.333 | air | stop |
| 4 | -9.579 | 0.389 | 1.545 / 56.1 | element 2, asphere |
| 5 | -1.684 | -0.23 | air | asphere |
| 6 | infinity | 0.26 | air |  |
| 7 | -5.43 | 0.23 | 1.66 / 20.4 | element 3, asphere |
| 8 | 3.867 | 0.404 | air | asphere |
| 9 | -4.576 | 0.895 | 1.639 / 23.3 | element 4, asphere |
| 10 | -1.015 | 0.219 | air | asphere |
| 11 | -98.91 | 0.354 | 1.639 / 23.3 | element 5, asphere |
| 12 | 1.052 | 0.6 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.258 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.74202 | -4.225E-02 | 6.4989E-02 | -2.4717E-01 | 2.9999E-01 | -1.8373E-01 | 0 | 0 |
| 2 | 3.4996 | 9.3042E-04 | -1.0056E-01 | 2.1658E-01 | -3.3927E-01 | 1.4581E-01 | 0 | 0 |
| 4 | -82.524 | -1.7807E-02 | -1.4051E-01 | 1.9369E-01 | -3.3258E-01 | 3.1566E-01 | -1.9017E-01 | 0 |
| 5 | -4.9981 | 1.1484E-01 | -8.7616E-01 | 2.264E+00 | -3.6739E+00 | 3.0039E+00 | -1.0048E+00 | 0 |
| 7 | -31.452 | -2.249E-01 | -1.725E-01 | 8.8896E-01 | -1.7119E+00 | 1.2425E+00 | -2.7529E-01 | 0 |
| 8 | -12.855 | -3.3846E-01 | 4.9586E-01 | -7.6847E-01 | 8.4059E-01 | -5.9247E-01 | 1.9365E-01 | 0 |
| 9 | -8.0491 | -4.3001E-02 | -1.4434E-02 | -2.6178E-02 | -2.2685E-01 | 5.0312E-01 | -4.0756E-01 | 1.1508E-01 |
| 10 | -1.0309 | 2.9395E-01 | -4.761E-01 | 4.9297E-01 | -3.5954E-01 | 1.645E-01 | -3.9241E-02 | 3.6183E-03 |
| 11 | -90 | -1.2312E-01 | -9.6964E-02 | 1.1928E-01 | -4.9787E-02 | 1.0827E-02 | -1.2369E-03 | 5.8764E-05 |
| 12 | -6.167 | -1.3241E-01 | 5.6184E-02 | -1.8318E-02 | 4.0975E-03 | -5.9494E-04 | 4.9544E-05 | -1.7461E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.42 | mm | 0.0137 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.99 | mm | 0.0319 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.69 | mm | 0.0295 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.39 | mm | 0.0271 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.86 | mm | 0.0149 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.63 | mm | 0.013 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
