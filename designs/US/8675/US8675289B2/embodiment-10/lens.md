# Miniature camera lens, 5 elements, 2.86 mm, f/2.07

- lens: US8675289B2/embodiment-10
- source: US8675289B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.86
- f_number: 2.07
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.86 mm at f/2.07, with a
half field of 37.9 degrees.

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
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.17 | air | stop |
| 2 | 1.3142 | 0.429 | 1.535 / 56.3 | element 1, asphere |
| 3 | 4.5455 | 0.198 | air | asphere |
| 4 | 3.6996 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.56255 | 0.087 | air | asphere |
| 6 | 5.6209 | 0.43 | 1.53 / 55.8 | element 3, asphere |
| 7 | -1.49727 | 0.348 | air | asphere |
| 8 | -0.72009 | 0.27 | 1.614 / 25.6 | element 4, asphere |
| 9 | -0.73727 | 0.124 | air | asphere |
| 10 | -28.9855 | 0.92 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.51322 | 0.35 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0155534 | -1.42218E-02 | 1.45062E-01 | -5.03269E-01 | 1.06018E+00 | -1.10184E+00 | 8.55185E-02 | 0 |
| 3 | 8.84563 | -1.38917E-01 | 5.53575E-02 | 5.4291E-02 | -5.70777E-01 | 2.45858E-02 | -1.22676E-01 | 0 |
| 4 | -59.6062 | -5.17153E-01 | 6.91914E-01 | -1.3946E+00 | 6.83355E-01 | -4.66057E-02 | 7.84949E-02 | 0 |
| 5 | -12.0071 | -2.96791E-01 | 4.31789E-01 | -5.17382E-01 | 6.74296E-02 | -3.7384E-02 | 1.52831E-02 | 0 |
| 6 | -17.6668 | -2.31245E-01 | 8.54414E-03 | 6.25366E-01 | -1.46789E-01 | -1.70491E+00 | 2.94968E+00 | -1.818E+00 |
| 7 | 1.20218 | -2.61919E-02 | -5.97714E-02 | 1.78594E-01 | 8.11168E-01 | -5.25303E-01 | -2.83432E-05 | 0 |
| 8 | -0.939451 | 1.23337E-02 | -1.94308E-01 | 1.33642E+00 | -1.34779E+00 | 1.89653E-01 | 4.02431E-01 | -4.23905E-01 |
| 9 | -0.666223 | 1.27413E-01 | 4.03586E-02 | 2.07054E-01 | 8.09121E-02 | -1.56096E-01 | -1.03956E-01 | 1.08742E-01 |
| 10 | 1 | -2.39529E-01 | 1.0374E-01 | -4.96521E-02 | 1.21381E-02 | 5.31833E-03 | -4.75049E-04 | -6.22991E-04 |
| 11 | -7.76717 | -9.54901E-02 | 4.41261E-02 | -2.07573E-02 | 5.93182E-03 | -9.41511E-04 | 6.12254E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.86 | mm | 0.0114 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.31 | mm | 0.0265 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.36 | mm | 0.0349 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.28 | mm | 0.0182 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.1 | mm | 0.0808 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.69 | mm | 0.0215 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
