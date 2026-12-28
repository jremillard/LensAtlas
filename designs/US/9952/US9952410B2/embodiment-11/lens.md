# Wide-angle lens, 6 elements, 1.25 mm, f/1.98

- lens: US9952410B2/embodiment-11
- source: US9952410B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.25
- f_number: 1.98
- half_field_deg: 89
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.25 mm at f/1.98, with a half field of 89 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 89 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.3 | 0.8 | 1.535 / 55.8 | element 1, asphere |
| 2 | 1.279 | 2.205 | air | asphere |
| 3 | -2.503 | 1.456 | 1.639 / 23.3 | element 2, asphere |
| 4 | -3.672 | 0.475 | air | asphere |
| 5 | 1.861 | 0.618 | 1.544 / 55.9 | element 3, asphere |
| 6 | -3.418 | -0.123 | air | asphere |
| 7 | infinity | 0.677 | air | stop |
| 8 | -4.129 | 0.665 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.817 | 0.062 | air | asphere |
| 10 | -1.265 | 0.526 | 1.66 / 20.4 | element 5, asphere |
| 11 | 3.128 | 0.05 | air | asphere |
| 12 | 7.476 | 0.885 | 1.544 / 55.9 | element 6, asphere |
| 13 | -3.227 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.387 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.3954 | 2.8165E-03 | -6.1054E-04 | 4.2208E-05 | -1.2393E-06 | 0 | 0 |
| 2 | -0.41202 | 6.4884E-03 | 1.4619E-03 | 2.5215E-03 | -1.0302E-03 | 0 | 0 |
| 3 | -0.34677 | -4.4579E-03 | -1.0017E-02 | 2.2353E-02 | -8.1112E-03 | 8.9159E-04 | 0 |
| 4 | 6.2312 | 3.7513E-03 | 2.8235E-04 | 5.0608E-02 | -3.4805E-02 | 9.2632E-03 | 0 |
| 5 | -9.1867 | 9.2979E-02 | -2.7234E-02 | -2.8881E-01 | 5.4739E-01 | -3.8331E-01 | 0 |
| 6 | -62.785 | -1.5916E-01 | 1.6068E-01 | -1.9548E-01 | 1.0185E-01 | -6.5929E-02 | 0 |
| 8 | -90 | 3.128E-03 | 2.9858E-01 | -1.1022E+00 | 1.3963E+00 | -6.8491E-01 | 0 |
| 9 | -1.7714 | 8.5492E-01 | -1.7621E+00 | 1.6576E+00 | -6.8775E-01 | 5.3425E-02 | 0 |
| 10 | -0.4535 | 5.3625E-01 | -1.3097E+00 | 1.5328E+00 | -7.6877E-01 | 1.2058E-01 | 0 |
| 11 | -70.684 | 9.5546E-02 | -1.0911E-01 | 6.3375E-02 | 4.6055E-03 | -8.8703E-03 | 0 |
| 12 | -38.485 | 3.3434E-01 | -4.0973E-01 | 3.1421E-01 | -1.4337E-01 | 3.6917E-02 | -4.1764E-03 |
| 13 | -0.51585 | 1.6687E-01 | -1.2832E-01 | 1.3211E-01 | -8.6719E-02 | 3.0722E-02 | -4.393E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.25 | mm | 0.006 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.94 | mm | 0.0235 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -23.92 | mm | 0.191 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.31 | mm | 0.0185 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.75 | mm | 0.014 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.3 | mm | 0.051 | printed | TABLE-US-00030 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.27 | mm | 0.0342 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
