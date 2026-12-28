# Miniature camera lens, 6 elements, 3.61 mm, f/2.4

- lens: US9429737B2/embodiment-9
- source: US9429737B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.61
- f_number: 2.4
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens system".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.61 mm at f/2.4, with a half field
of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.233 | 0.331 | 1.566 / 61.1 | element 1, asphere |
| 2 | 50.58 | 0 | air | asphere |
| 3 | infinity | 0.04 | air | stop |
| 4 | 4.736 | 0.376 | 1.544 / 55.9 | element 2, asphere |
| 5 | -917.431 | 0.25 | air | asphere |
| 6 | -8.929 | 0.36 | 1.535 / 56.3 | element 3, asphere |
| 7 | -3.185 | 0.25 | air | asphere |
| 8 | -0.885 | 0.31 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.543 | 0.03 | air | asphere |
| 10 | 1.306 | 0.35 | 1.535 / 56.3 | element 5, asphere |
| 11 | 3.996 | 0.402 | air | asphere |
| 12 | 2.086 | 0.91 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.567 | 0.492 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.499 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.6696 | -4.2583E-02 | 2.4025E-02 | -4.7855E-02 | 3.9453E-02 | 1.2321E-02 | 0 | 0 |
| 2 | 3 | -2.5116E-01 | 7.1515E-01 | -1.3143E+00 | 1.3484E+00 | -5.3101E-01 | 0 | 0 |
| 4 | -2.7243 | -2.8616E-01 | 7.1316E-01 | -1.5094E+00 | 1.47E+00 | -7.278E-01 | 0 | 0 |
| 5 | -1136700 | -2.1773E-01 | -6.7199E-02 | 1.8394E-02 | -2.5422E-01 | 4.3056E-01 | -2.3397E-01 | 0 |
| 6 | -20 | -1.559E-01 | -1.0564E-01 | 3.5621E-04 | 2.7096E-01 | -2.2734E-01 | 1.2124E-01 | 0 |
| 7 | -2.896 | -1.3402E-01 | -1.1398E-01 | 3.3246E-02 | 1.6329E-01 | -1.7814E-01 | 1.043E-01 | 0 |
| 8 | -3.8775 | -3.5156E-01 | 5.1129E-02 | 5.6625E-01 | -6.5299E-01 | 4.569E-01 | -1.5103E-01 | 0 |
| 9 | 2.5785 | -3.0132E-01 | 3.0096E-01 | 1.0006E-02 | -9.5128E-02 | 9.074E-02 | -2.7069E-02 | 0 |
| 10 | -9.0832 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 3 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -11.867 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -3.0883 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.61 | mm | 0.0144 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.09 | mm | 0.0487 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.66 | mm | 0.0693 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.07 | mm | 0.0726 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.29 | mm | 0.0183 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.47 | mm | 0.0278 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -30.15 | mm | 0.241 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
