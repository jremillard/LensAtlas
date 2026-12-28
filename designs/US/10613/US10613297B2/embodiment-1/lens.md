# Miniature camera lens, 6 elements, 4.41 mm, f/1.85

- lens: US10613297B2/embodiment-1
- source: US10613297B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.41
- f_number: 1.85
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.41 mm at f/1.85, with a half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.351 | air | stop |
| 2 | 2.031 | 0.79 | 1.545 / 56.1 | element 1, asphere |
| 3 | 237.357 | 0.057 | air | asphere |
| 4 | 2943.776 | 0.236 | 1.671 / 19.5 | element 2, asphere |
| 5 | 6.414 | 0.391 | air | asphere |
| 6 | 21.229 | 0.591 | 1.66 / 20.4 | element 3, asphere |
| 7 | 24.268 | 0.252 | air | asphere |
| 8 | -4.387 | 0.8 | 1.545 / 56.1 | element 4, asphere |
| 9 | -1.687 | 0.082 | air | asphere |
| 10 | 2.758 | 0.35 | 1.614 / 26 | element 5, asphere |
| 11 | 1.742 | 0.667 | air | asphere |
| 12 | 5.609 | 0.506 | 1.534 / 55.9 | element 6, asphere |
| 13 | 1.907 | 0.3 | air | asphere |
| 14 | infinity | 0.15 | 1.517 / 64.2 |  |
| 15 | infinity | 0.432 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.11567 | -1.6681E-03 | 7.459E-03 | -2.2226E-02 | 2.0623E-02 | -8.1586E-03 | 3.1279E-13 | 0 |
| 3 | -87.665 | -1.1017E-01 | 1.4093E-01 | 1.2063E-02 | -1.7029E-01 | 1.235E-01 | -2.7943E-02 | -1.0571E-13 |
| 4 | -17.407 | -1.6455E-01 | 2.812E-01 | -1.3012E-01 | -9.641E-02 | 1.0771E-01 | -2.5877E-02 | 0 |
| 5 | -90 | -6.9721E-02 | 1.4858E-01 | -1.5243E-01 | 7.9337E-02 | -3.4837E-02 | 1.1198E-02 | 0 |
| 6 | 83.881 | -1.1408E-01 | 5.9835E-02 | -1.8407E-01 | 3.1091E-01 | -3.2126E-01 | 1.6818E-01 | -3.2259E-02 |
| 7 | -90 | -8.2824E-02 | 5.9401E-02 | -1.0404E-01 | 1.0669E-01 | -6.6209E-02 | 2.4288E-02 | -3.4514E-03 |
| 8 | 2.6067 | -2.2639E-02 | 4.8714E-02 | -5.067E-02 | 1.6653E-02 | 2.7159E-03 | -1.3858E-03 | 0 |
| 9 | -1.0521 | 1.58E-02 | 2.3033E-02 | -3.8647E-02 | 3.0152E-02 | -1.3342E-02 | 3.3593E-03 | -3.6032E-04 |
| 10 | -0.62891 | -9.3542E-02 | 2.5342E-02 | -2.1378E-02 | 1.043E-02 | -2.8925E-03 | 3.1413E-04 | 0 |
| 11 | -1.3523 | -1.1382E-01 | 3.3023E-02 | -9.1089E-03 | 1.8807E-03 | -2.3455E-04 | 1.5012E-05 | -3.6967E-07 |
| 12 | -6.4215 | -1.2427E-01 | 2.0065E-02 | 4.1174E-03 | -1.8409E-03 | 2.5931E-04 | -1.6533E-05 | 4.0036E-07 |
| 13 | -0.98756 | -1.5426E-01 | 5.2976E-02 | -1.5602E-02 | 3.2528E-03 | -4.2921E-04 | 3.1143E-05 | -9.2537E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.41 | mm | 0.0176 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.75 | mm | 0.03 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.58 | mm | 0.0766 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 238.44 | mm | 1.91 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.55 | mm | 0.0364 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.87 | mm | 0.071 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.68 | mm | 0.0454 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
