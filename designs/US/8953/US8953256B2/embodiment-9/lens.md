# Miniature camera lens, 5 elements, 3.998 mm, f/2.25

- lens: US8953256B2/embodiment-9
- source: US8953256B2
- example: Embodiment 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.998
- f_number: 2.25
- half_field_deg: 35.19
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 3.998 mm at f/2.25, with a half field of 35.19
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.19 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.696 | 0.611 | 1.5253 / 55.95 | element 1, asphere |
| 2 | -11.391 | 0.146 | air | stop, asphere |
| 3 | -2.046 | 0.28 | 1.632 / 23.4 | element 2, asphere |
| 4 | -23.588 | 0.118 | air | asphere |
| 5 | 1.302 | 0.28 | 1.585 / 29.9 | element 3, asphere |
| 6 | 1.615 | 0.622 | air | asphere |
| 7 | -2.809 | 0.692 | 1.5253 / 55.95 | element 4, asphere |
| 8 | -0.985 | 0.06 | air | asphere |
| 9 | -14.057 | 0.697 | 1.5253 / 55.95 | element 5, asphere |
| 10 | 1.455 | 0.3 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.891 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.076 | -5.432E-02 | 2.361E-02 | -1.499E-01 | 1.72E-01 | -1.551E-01 | 4.539E-02 | -6.659E-03 |
| 2 | 0 | 3.254E-03 | -8.393E-02 | 6.447E-02 | -6.35E-02 | 2.486E-02 | 2.737E-02 | -2.716E-02 |
| 3 | 0 | 2.967E-01 | -3.488E-01 | 3.102E-01 | 6.903E-02 | -4.549E-01 | 4.807E-01 | -1.824E-01 |
| 4 | 0 | 3.153E-02 | 1.439E-02 | 2.335E-02 | -2.057E-02 | 6.695E-02 | -4.919E-02 | -7.186E-03 |
| 5 | 0 | -3.29E-01 | 1.163E-01 | -3.603E-01 | 4.883E-01 | -2.558E-01 | 3.214E-02 | -1.353E-03 |
| 6 | 0 | -1.873E-02 | -2.773E-01 | 2.171E-01 | 2.021E-02 | -9.593E-02 | 4.049E-02 | -4.437E-03 |
| 7 | 0 | 3.347E-02 | 5.347E-03 | -3.285E-02 | 1.371E-01 | -1.816E-01 | 1.076E-01 | -2.592E-02 |
| 8 | -0.6285 | 2.6E-01 | -1.904E-01 | 1.498E-01 | -3.397E-02 | 5.77E-04 | -2.267E-03 | 9.082E-04 |
| 9 | 0 | -5.737E-02 | 9.633E-03 | 1.925E-02 | -1.11E-02 | 2.512E-03 | -2.316E-04 | 3.474E-06 |
| 10 | -8.945 | -8.546E-02 | 4.794E-02 | -2.235E-02 | 7.199E-03 | -1.491E-03 | 1.765E-04 | -8.949E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.998 | mm | 0.016 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.857 | mm | 0.0229 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.562 | mm | 0.0285 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.553 | mm | 0.0204 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.19 deg | 2.87 | mm | 0.0574 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
