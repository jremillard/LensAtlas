# Miniature camera lens, 5 elements, 3.14 mm, f/2.6

- lens: US8717688B2/embodiment-3
- source: US8717688B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.14
- f_number: 2.6
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.14 mm at f/2.6, with a half field
of 35.5 degrees.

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
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | stop |
| 2 | 1.302 | 0.473 | 1.544 / 55.9 | element 1, asphere |
| 3 | 24.508 | 0.208 | air | asphere |
| 4 | -1.283 | 0.261 | 1.64 / 23.3 | element 2, asphere |
| 5 | -2.913 | 0.144 | air | asphere |
| 6 | 1.596 | 0.27 | 1.544 / 55.9 | element 3, asphere |
| 7 | 4.139 | 0.445 | air | asphere |
| 8 | -1.177 | 0.29 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.71 | 0.235 | air | asphere |
| 10 | 1.337 | 0.603 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.158 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.344 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.2487 | 2.5561E-02 | 1.7727E-01 | -1.2128E+00 | 2.8177E+00 | -4.1364E+00 | 1.3085E+00 |
| 3 | -1 | -1.4051E-01 | -2.9054E-01 | 1.8364E-01 | -1.3884E+00 | 2.2386E+00 | -1.105E+00 |
| 4 | -2.4615 | 6.5273E-02 | 6.6311E-02 | -6.5962E-01 | 9.8649E-01 | 7.5277E-01 | -7.0801E-01 |
| 5 | 2.5583 | 6.8599E-03 | 6.2681E-01 | -8.2213E-01 | -3.1506E-02 | 1.7639E+00 | -1.2369E+00 |
| 6 | -6.9186 | -2.274E-01 | 4.1043E-01 | -1.648E+00 | 4.1271E+00 | -7.1358E+00 | 4.191E+00 |
| 7 | -13.772 | -8.7926E-02 | -3.6436E-01 | 1.1751E+00 | -1.8858E+00 | 9.6918E-01 | 5.0123E-02 |
| 8 | -1.4719 | 3.0055E-03 | -4.4625E-01 | 5.14E-01 | 9.5809E-01 | -1.489E+00 | 5.0814E-01 |
| 9 | -1.7548 | -3.0964E-01 | 5.5121E-01 | -9.7942E-01 | 1.3887E+00 | -9.0353E-01 | 2.0523E-01 |
| 10 | -11.298 | -1.7523E-01 | 1.0142E-04 | 9.116E-02 | -8.8926E-02 | 3.4918E-02 | -4.7031E-03 |
| 11 | -4.58 | -1.7135E-01 | 1.2917E-01 | -8.3309E-02 | 3.21E-02 | -7.1278E-03 | 6.9015E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.14 | mm | 0.0126 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.51 | mm | 0.0201 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.82 | mm | 0.0306 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.58 | mm | 0.0686 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 91.99 | mm | 0.736 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated 92.8546): nearly powerless element, the rounded radii
  give 92.85 instead of 91.99.
