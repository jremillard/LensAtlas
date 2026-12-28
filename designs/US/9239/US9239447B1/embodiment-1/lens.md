# Miniature camera lens, 6 elements, 3.96 mm, f/2.15

- lens: US9239447B1/embodiment-1
- source: US9239447B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.96
- f_number: 2.15
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.96 mm at f/2.15, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.302 | air | stop |
| 2 | 1.549 | 0.652 | 1.544 / 55.9 | element 1, asphere |
| 3 | 92.224 | 0.05 | air | asphere |
| 4 | 10.708 | 0.241 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.615 | 0.685 | air | asphere |
| 6 | 3.429 | 0.24 | 1.639 / 23.5 | element 3, asphere |
| 7 | 3.054 | 0.244 | air | asphere |
| 8 | -5.954 | 0.499 | 1.544 / 55.9 | element 4, asphere |
| 9 | -8.317 | 0.048 | air | asphere |
| 10 | 4.928 | 0.28 | 1.544 / 55.9 | element 5, asphere |
| 11 | 5.646 | 0.07 | air | asphere |
| 12 | 1.457 | 0.769 | 1.514 / 56.8 | element 6, asphere |
| 13 | 1.378 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.44313 | -1.2788E-02 | 1.8539E-03 | -1.6492E-02 | -7.0661E-03 | 3.5734E-02 | -3.2619E-02 | 6.3128E-05 |
| 3 | -1 | -2.5141E-02 | 5.8918E-02 | 7.2414E-03 | -1.65E-01 | 1.2746E-01 | -3.4693E-02 | 2.3041E-05 |
| 4 | -1 | -5.7678E-02 | 1.2557E-01 | -5.5608E-02 | -1.3466E-01 | 1.1268E-01 | -9.7432E-03 | -2.5159E-05 |
| 5 | -8.6589 | 4.742E-02 | 7.4536E-02 | -7.6446E-02 | 1.3383E-01 | -1.8561E-01 | 1.273E-01 | 7.4997E-04 |
| 6 | 3 | -1.2154E-01 | -3.9719E-02 | 1.3118E-01 | -2.3966E-01 | 1.6573E-01 | -4.057E-02 | -5.1279E-03 |
| 7 | -19.961 | -1.9403E-02 | -1.8838E-01 | 3.6968E-01 | -4.4923E-01 | 3.1065E-01 | -1.1476E-01 | 1.7666E-02 |
| 8 | -12.633 | -6.4412E-02 | -1.9272E-01 | 3.7461E-01 | -2.6436E-01 | 9.5975E-02 | -1.8028E-02 | 1.3788E-03 |
| 9 | 2.7874 | -3.8931E-01 | 2.8671E-01 | -1.0535E-01 | 3.3465E-02 | -1.0912E-02 | 2.4546E-03 | -2.39E-04 |
| 10 | -4.6368 | 8.7979E-02 | -3.3681E-01 | 3.6119E-01 | -2.1145E-01 | 6.5865E-02 | -1.0164E-02 | 6.1206E-04 |
| 11 | -19.334 | 3.1275E-01 | -5.6877E-01 | 4.4528E-01 | -2.0855E-01 | 5.6912E-02 | -8.1822E-03 | 4.7624E-04 |
| 12 | -4.1293 | -1.6025E-01 | -1.0928E-02 | 3.1668E-02 | -1.0067E-02 | 1.4906E-03 | -1.1046E-04 | 3.3015E-06 |
| 13 | -1.521 | -1.8371E-01 | 5.7918E-02 | -1.004E-02 | 1.1001E-03 | -1.4887E-04 | 1.8862E-05 | -9.5413E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.96 | mm | 0.0158 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.89 | mm | 0.0231 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.48 | mm | 0.0438 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -58.18 | mm | 0.465 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -41.62 | mm | 0.333 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 62.64 | mm | 0.501 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 21.58 | mm | 0.173 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
