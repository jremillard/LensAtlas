# Miniature camera lens, 6 elements, 3.413 mm, f/2.4

- lens: US9335519B2/embodiment-2
- source: US9335519B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.413
- f_number: 2.4
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.413 mm at
f/2.4, with a half field of 38 degrees.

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
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.022515 | air | stop |
| 2 | 4.24829 | 0.642602 | 1.585 / 40.6 | element 1, asphere |
| 3 | -18.1329 | 0.670088 | air | asphere |
| 4 | -8.4625 | 0.319658 | 1.601 / 23.3 | element 2, asphere |
| 5 | 3.52781 | 0.07536 | air | asphere |
| 6 | 3.6478 | 0.900314 | 1.565 / 58 | element 3, asphere |
| 7 | -53.6219 | 0.277289 | air | asphere |
| 8 | -1.918 | 0.862184 | 1.565 / 58 | element 4, asphere |
| 9 | -2.09713 | 0.05 | air | asphere |
| 10 | 3.65405 | 0.947617 | 1.565 / 58 | element 5, asphere |
| 11 | -1.96828 | 0.05 | air | asphere |
| 12 | 0.97772 | 0.3 | 1.64 / 23.3 | element 6, asphere |
| 13 | 0.57934 | 1.00641 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.486298 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -9.85512 | -1.09654E-03 | -2.42392E-02 | 1.6726E-02 | -3.07911E-02 | 0 | 0 |
| 3 | 33.075908 | -5.01247E-02 | -3.29618E-02 | 6.72303E-03 | -1.82157E-02 | 0 | 0 |
| 4 | 49.837327 | -8.75059E-02 | -5.00079E-02 | 1.48278E-02 | -3.13209E-02 | 0 | 0 |
| 5 | -28.577922 | -1.68243E-02 | -5.87559E-03 | 6.22816E-04 | 2.91751E-05 | 0 | 0 |
| 6 | -29.256708 | -1.90478E-02 | 3.91565E-03 | -4.83332E-04 | -5.28454E-05 | 0 | 0 |
| 7 | 50 | -6.01034E-03 | 4.15436E-03 | 3.58898E-04 | -6.94498E-04 | 0 | 0 |
| 8 | -4.538533 | 3.77821E-02 | 2.50879E-03 | -1.6475E-03 | -3.18088E-04 | 0 | 0 |
| 9 | -4.979675 | -4.10811E-02 | -1.45167E-03 | 9.49143E-04 | -3.6709E-05 | 0 | 0 |
| 10 | -0.240487 | 7.38282E-03 | -6.57414E-04 | 4.5386E-04 | -7.04502E-05 | 0 | 0 |
| 11 | -9.448272 | 4.7984E-02 | -2.83038E-03 | 1.33374E-05 | -1.42563E-05 | 0 | 0 |
| 12 | -3.396288 | -2.90907E-02 | -1.18895E-03 | 6.70672E-04 | -4.26366E-05 | 4.19554E-06 | -3.84531E-07 |
| 13 | -2.208444 | -4.2129E-02 | 5.38169E-03 | -4.05937E-04 | -1.89463E-05 | 7.89908E-06 | -4.8128E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4127 | mm | 0.0137 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.923 | mm | 0.0474 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.07 | mm | 0.0326 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.061 | mm | 0.0485 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 53.455 | mm | 0.428 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.404 | mm | 0.0192 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.128 | mm | 0.025 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A12, A14 of surfaces 8, 10, 12,
  13 are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
