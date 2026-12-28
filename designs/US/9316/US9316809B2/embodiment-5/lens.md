# Miniature camera lens, 4 elements, 2.8 mm, f/2.22

- lens: US9316809B2/embodiment-5
- source: US9316809B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.8
- f_number: 2.22
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
imaging device and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
2.8 mm at f/2.22, with a half field of 38.3 degrees.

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
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.128 | air | stop |
| 2 | 1.306 | 0.659 | 1.544 / 55.9 | element 1, asphere |
| 3 | -10.09 | 0.227 | air | asphere |
| 4 | -1.002 | 0.338 | 1.634 / 23.8 | element 2, asphere |
| 5 | -0.8 | 0.144 | air | asphere |
| 6 | -1.32 | 0.408 | 1.634 / 23.8 | element 3, asphere |
| 7 | infinity | 0.206 | air | asphere |
| 8 | 1.104 | 0.568 | 1.535 / 55.7 | element 4, asphere |
| 9 | 1.057 | 0.45 | air | asphere |
| 10 | infinity | 0.175 | 1.517 / 64.2 |  |
| 11 | infinity | 0.325 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.5129 | 2.8558E-02 | 3.5112E-02 | -7.8922E-01 | 1.4215E+00 | -5.7288E-01 | -3.9443E+00 | 3.1711E+00 |
| 3 | -37.931 | -2.4625E-01 | -6.2599E-01 | 1.4205E+00 | -3.9616E+00 | 1.0338E+01 | -1.3716E+01 | 6.1682E+00 |
| 4 | -2.1436 | -6.5474E-02 | -5.2105E-01 | 4.1057E+00 | -8.4082E+00 | 1.1251E+01 | -1.0601E+01 | 4.734E+00 |
| 5 | -5.9982 | 2.735E-01 | -6.1322E-01 | 2.072E+00 | -5.8726E-01 | -3.407E+00 | 4.9886E+00 | -2.0533E+00 |
| 6 | -23.677 | 9.412E-01 | -3.4881E+00 | 7.9043E+00 | -1.2193E+01 | 1.104E+01 | -4.7636E+00 | 3.5024E-01 |
| 7 | -1 | 1.2293E-01 | -2.8911E-01 | 4.0318E-01 | -4.1189E-01 | 2.5872E-01 | -8.7395E-02 | 1.1735E-02 |
| 8 | -9.122 | -2.0233E-01 | 7.9213E-02 | -2.1769E-03 | -8.3816E-04 | -2.0127E-03 | 7.8774E-04 | -8.4295E-05 |
| 9 | -5.9058 | -1.4542E-01 | 9.6653E-02 | -7.1235E-02 | 3.8053E-02 | -1.3144E-02 | 2.5107E-03 | -1.9442E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.8 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.17 | mm | 0.0174 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.79 | mm | 0.0303 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.08 | mm | 0.0166 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.45 | mm | 0.116 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
