# Miniature camera lens, 6 elements, 4.1 mm, f/2.15

- lens: US10007093B2/embodiment-3
- source: US10007093B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.1
- f_number: 2.15
- half_field_deg: 39.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.1 mm at f/2.15, with a half field of 39.8 degrees.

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
- Half field: 39.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.985 | 0.696 | 1.544 / 55.9 | element 1, asphere |
| 2 | 4.475 | 0.139 | air | asphere |
| 3 | infinity | 0.023 | air | stop |
| 4 | 4.86 | 0.5 | 1.66 / 20.4 | element 2, asphere |
| 5 | 2.396 | 0.05 | air | asphere |
| 6 | 3.484 | 0.901 | 1.544 / 55.9 | element 3, asphere |
| 7 | -5.273 | 0.23 | air | asphere |
| 8 | -3.685 | 0.35 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.737 | 0.05 | air | asphere |
| 10 | -6.989 | 0.4 | 1.66 / 20.4 | element 5, asphere |
| 11 | -7.963 | 0.61 | air | asphere |
| 12 | -2.038 | 0.5 | 1.515 / 56.5 | element 6, asphere |
| 13 | 4.007 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.0392 | 1.1885E-02 | 1.7472E-02 | -1.134E-02 | 7.4403E-03 |
| 2 | 1 | -4.6281E-02 | 3.0284E-02 | 1.5223E-02 | -1.7886E-02 |
| 4 | -1 | -1.1774E-01 | 6.3394E-02 | -2.2819E-02 | -1.5274E-02 |
| 5 | -14.749 | -1.7029E-03 | 1.466E-02 | 7.6991E-03 | -1.3526E-02 |
| 6 | -8.8156 | -4.0074E-02 | 7.5755E-02 | -3.1953E-02 | 2.0128E-03 |
| 7 | -50 | -6.4062E-02 | -2.4487E-02 | -1.6466E-03 | -3.1038E-04 |
| 8 | 7.3968 | 4.1069E-02 | -4.6216E-02 | -6.1057E-02 | 3.2788E-02 |
| 9 | -10.665 | -4.66E-02 | -7.0063E-02 | 2.0231E-02 | 5.5499E-03 |
| 10 | -19.374 | 8.1009E-02 | -2.7085E-01 | 1.6322E-01 | -3.7544E-02 |
| 11 | -1 | 2.2999E-02 | -9.3708E-02 | 3.7317E-02 | -5.1909E-03 |
| 12 | -5.7675 | -1.0843E-01 | -8.1441E-03 | 1.9511E-03 | 1.2874E-03 |
| 13 | -1 | -7.0481E-02 | 1.4554E-02 | -1.7534E-03 | 8.2109E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.97 | mm | 0.0478 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.79 | mm | 0.0623 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.68 | mm | 0.0454 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -103.45 | mm | 0.828 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.55 | mm | 0.0204 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
