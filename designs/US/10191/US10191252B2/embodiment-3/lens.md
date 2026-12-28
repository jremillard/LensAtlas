# Miniature camera lens, 7 elements, 5.85 mm, f/1.45

- lens: US10191252B2/embodiment-3
- source: US10191252B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.85
- f_number: 1.45
- half_field_deg: 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
system, image capturing apparatus and electronic device". It has 7 elements and 12 aspheric
surfaces. The focal length is 5.85 mm at f/1.45, with a half field of 23.5 degrees.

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
- Half field: 23.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.358 | 1.667 | 1.545 / 56.1 | element 1, asphere |
| 2 | -4.69 | -0.139 | air | asphere |
| 3 | infinity | 0.179 | air | stop |
| 4 | -3.075 | 0.23 | 1.639 / 23.3 | element 2, asphere |
| 5 | -7.654 | 0.03 | air | asphere |
| 6 | 5.317 | 0.506 | 1.544 / 56 | element 3, asphere |
| 7 | 3.105 | 0.979 | air | asphere |
| 8 | 81.381 | 0.535 | 1.66 / 20.4 | element 4, asphere |
| 9 | 13.105 | 0.239 | air | asphere |
| 10 | 27.545 | 0.849 | 1.544 / 56 | element 5, asphere |
| 11 | -3.929 | 0.02 | 1.485 / 53.2 | element 6, asphere |
| 12 | 1.961 | 0.558 | 1.584 / 28.2 | element 7, asphere |
| 13 | 3.474 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.4698 | 1.1579E-02 | -1.2272E-03 | 7.073E-04 | -2.304E-04 | 1.1097E-05 | 0 | 0 |
| 2 | 3.9096 | 9.6787E-02 | -5.8725E-02 | 2.1995E-02 | -4.2667E-03 | 3.4395E-04 | 0 | 0 |
| 4 | -6.4862 | 1.9013E-01 | -1.2679E-01 | 4.7864E-02 | -8.6898E-03 | 5.9412E-04 | 0 | 0 |
| 5 | 19.182 | 2.8936E-01 | -1.733E-01 | 5.8288E-02 | -4.7163E-03 | -5.1937E-04 | 0 | 0 |
| 6 | -72.648 | 2.043E-01 | -1.4086E-01 | 5.5719E-02 | -9.6962E-03 | 5.1909E-04 | 0 | 0 |
| 7 | -25.827 | 6.1095E-02 | -4.1258E-02 | 1.6914E-02 | -6.4765E-03 | 8.8803E-04 | 0 | 0 |
| 8 | -90 | -6.4092E-02 | 6.8672E-02 | -1.3426E-01 | 1.2581E-01 | -6.5284E-02 | 1.2988E-02 | 0 |
| 9 | 67.977 | -9.0895E-02 | 6.5432E-02 | -8.2094E-02 | 6.0292E-02 | -2.5196E-02 | 4.3151E-03 | 0 |
| 10 | -20.253 | -7.4824E-02 | 2.7228E-02 | -5.8938E-02 | 5.4251E-02 | -2.3865E-02 | 3.9876E-03 | 0 |
| 11 | -0.59978 | 4.5533E-01 | -3.6124E-01 | 1.5594E-01 | -4.1667E-02 | 5.9315E-03 | -3.2942E-04 | 0 |
| 12 | -1.7242 | -1.5672E-01 | 7.552E-02 | -2.1234E-02 | -8.3404E-05 | 1.6587E-03 | -4.1157E-04 | 3.3167E-05 |
| 13 | 0.83171 | -9.9047E-02 | 3.8034E-02 | -1.6674E-02 | 5.3516E-03 | -1.1072E-03 | 1.2494E-04 | -5.9017E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.85 | mm | 0.0234 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.14 | mm | 0.0251 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.21 | mm | 0.0657 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.92 | mm | 0.119 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -23.74 | mm | 0.19 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.38 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 6.79 | mm | 0.0543 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
