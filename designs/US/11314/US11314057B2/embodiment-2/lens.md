# Miniature camera lens, 6 elements, 3.338 mm, f/1.9

- lens: US11314057B2/embodiment-2
- source: US11314057B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.338
- f_number: 1.9
- half_field_deg: 38.72
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of +−−−+− refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.338 mm at f/1.9, with a half field of 38.72 degrees.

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
- Half field: 38.715 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.251 | air | stop in the patent, stop |
| 2 | 1.626 | 0.584 | 1.5457 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 2.531 | 0.052 | air | 2 in the patent, asphere |
| 4 | 2.591 | 0.181 | 1.6664 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.494 | 0.171 | air | 4 in the patent, asphere |
| 6 | 12.811 | 0.334 | 1.5457 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | 12.693 | 0.101 | air | 6 in the patent, asphere |
| 8 | 21.157 | 0.247 | 1.6664 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 6.977 | 0.107 | air | 8 in the patent, asphere |
| 10 | -11.115 | 0.643 | 1.5457 / 55.95 | 9 in the patent, element 5, asphere |
| 11 | -1.128 | 0.898 | air | 10 in the patent, asphere |
| 12 | -9.077 | 0.198 | 1.5137 / 56.26 | 11 in the patent, element 6, asphere |
| 13 | 1.709 | 0.348 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5183 / 64.17 | 13 in the patent |
| 15 | infinity | 0.416 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.14671 | 1.3346E-03 | 4.7315E-02 | -1.375E-01 | 3.3177E-01 | -3.8213E-01 | 2.2389E-01 | -4.9425E-02 |
| 3 | -17.281 | -1.7251E-01 | 4.3377E-01 | -4.5609E-01 | 4.462E-01 | -2.9046E-01 | -2.2141E-01 | -1.0484E-01 |
| 4 | -7.0262 | -3.3753E-01 | 6.825E-01 | -4.3104E-01 | -1.9818E-02 | 7.5382E-02 | -1.9883E-01 | -2.6116E-01 |
| 5 | -3.2477 | -1.525E-01 | 5.8429E-01 | -8.7615E-01 | 1.5195E+00 | -2.1994E+00 | 1.7653E+00 | -5.7909E-01 |
| 6 | 184.74 | -1.431E-01 | -7.0152E-02 | 2.4084E-01 | -1.0982E+00 | 1.5444E+00 | -1.0569E+00 | -1.4184E-01 |
| 7 | 62.483 | -2.4447E-01 | -2.6299E-01 | 1.2619E+00 | -2.8068E+00 | 2.5877E+00 | -1.0998E+00 | 1.3262E-01 |
| 8 | -789.99 | -4.4465E-01 | 1.303E-01 | 1.3238E-01 | 4.6806E-01 | -2.1157E+00 | 2.0785E+00 | -5.8304E-01 |
| 9 | 29.109 | -2.7948E-01 | 2.3218E-02 | 3.2045E-01 | -4.1727E-01 | 1.8191E-01 | -2.6111E-02 | 9.0659E-04 |
| 10 | 79.257 | -1.7349E-02 | -8.3243E-02 | -5.27E-02 | 3.2387E-01 | -3.8506E-01 | 1.612E-01 | -1.6299E-02 |
| 11 | -1.5803 | -4.0208E-02 | -1.4807E-02 | -9.9822E-02 | 1.484E-01 | -9.4929E-02 | 1.859E-02 | 1.7086E-04 |
| 12 | 31.71 | -2.837E-01 | 1.0892E-01 | 2.5165E-03 | -1.6007E-02 | 4.2677E-03 | -5.6616E-04 | -4.1261E-05 |
| 13 | -8.0711 | -1.8322E-01 | 1.0698E-01 | -4.51E-02 | 1.3613E-02 | -2.6813E-03 | 2.7359E-04 | -9.4489E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.338 | mm | 0.0134 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.715 deg | 2.72 | mm | 0.0544 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Index: the patent says that the index is at the d line, but 2 of the 4 materials are known glasses
  or plastics that have this index for green light (546 to 555 nm), and none fits the d line. For
  example, 1.5183 is the glass or plastic with 1.51633 at the d line. So the line named in the
  patent is probably wrong. It is kept here as printed.
