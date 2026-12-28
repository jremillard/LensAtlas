# Miniature camera lens, 6 elements, 4.9 mm, f/2.5

- lens: US10175456B2/embodiment-1
- source: US10175456B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.9
- f_number: 2.5
- half_field_deg: 27.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.9 mm at f/2.5, with a half field of 27.5 degrees.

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
- Half field: 27.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.469 | 0.74 | 1.545 / 56 | element 1, asphere |
| 2 | -41.738 | 0.071 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | -5.689 | 0.21 | 1.66 / 20.4 | element 2, asphere |
| 5 | -161.97 | 0.091 | air | asphere |
| 6 | 3.525 | 0.25 | 1.639 / 23.5 | element 3, asphere |
| 7 | 1.905 | 0.802 | air | asphere |
| 8 | 10.294 | 0.365 | 1.66 / 20.4 | element 4, asphere |
| 9 | 14.598 | 0.538 | air | asphere |
| 10 | -86.857 | 0.342 | 1.545 / 56 | element 5, asphere |
| 11 | 3.51 | 0.062 | air | asphere |
| 12 | 2.557 | 0.602 | 1.642 / 22.5 | element 6, asphere |
| 13 | 3.088 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.389 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.89578 | 2.8975E-02 | 1.0889E-02 | -2.1823E-02 | 2.1205E-02 | -1.7592E-02 | 0 | 0 |
| 2 | 90 | 8.1348E-02 | -1.6126E-01 | 1.3303E-01 | -7.1162E-02 | 1.3586E-02 | 0 | 0 |
| 4 | -6.1064 | 2.9941E-01 | -4.7137E-01 | 7.299E-01 | -5.5653E-01 | 1.8673E-01 | 0 | 0 |
| 5 | 90 | 1.89E-01 | -1.4466E-01 | 5.2692E-01 | -3.7483E-01 | 2.3072E-01 | 0 | 0 |
| 6 | -52.682 | -9.7909E-02 | 2.3817E-01 | -6.4523E-02 | 4.1571E-02 | -2.4274E-02 | 0 | 0 |
| 7 | -4.4322 | -1.0358E-01 | 3.7538E-01 | -4.322E-01 | 3.9484E-01 | -2.0269E-01 | 0 | 0 |
| 8 | 42.971 | -9.3035E-02 | -3.1454E-02 | 9.1459E-02 | -1.402E-01 | 1.0606E-01 | -2.8945E-02 | 0 |
| 9 | 88.453 | -7.9168E-02 | -6.1501E-02 | 1.229E-01 | -1.2426E-01 | 6.4762E-02 | -1.2202E-02 | 0 |
| 10 | -1 | 6.8759E-02 | -2.7183E-01 | 2.4101E-01 | -1.2343E-01 | 3.0868E-02 | -2.572E-03 | 0 |
| 11 | -0.0094271 | -4.1894E-02 | -7.3129E-02 | 6.3341E-02 | -3.1045E-02 | 7.6548E-03 | -7.8085E-04 | 0 |
| 12 | -9.9717 | -1.8162E-01 | 1.4926E-01 | -9.3318E-02 | 3.7236E-02 | -8.8791E-03 | 1.1654E-03 | -6.4522E-05 |
| 13 | -11.005 | -1.3745E-01 | 8.3284E-02 | -4.0537E-02 | 1.3317E-02 | -2.6206E-03 | 2.7514E-04 | -1.1666E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.62 | mm | 0.021 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.94 | mm | 0.0715 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.91 | mm | 0.0553 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 51.18 | mm | 0.409 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.19 | mm | 0.0495 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 16.07 | mm | 0.129 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
