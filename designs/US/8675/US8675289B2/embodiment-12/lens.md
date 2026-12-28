# Miniature camera lens, 5 elements, 2.71 mm, f/2.2

- lens: US8675289B2/embodiment-12
- source: US8675289B2
- example: Embodiment 12, TABLE-US-00033 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.71
- f_number: 2.2
- half_field_deg: 39.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.71 mm at f/2.2, with a
half field of 39.6 degrees.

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
- Half field: 39.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.084 | air | stop |
| 2 | 1.54163 | 0.653 | 1.53 / 55.8 | element 1, asphere |
| 3 | -5.4872 | 0.193 | air | asphere |
| 4 | -2.16779 | 0.22 | 1.632 / 23.4 | element 2, asphere |
| 5 | -33.7323 | 0.155 | air | asphere |
| 6 | -8.2249 | 0.477 | 1.53 / 55.8 | element 3, asphere |
| 7 | -0.82442 | 0.225 | air | asphere |
| 8 | -0.62892 | 0.334 | 1.607 / 26.6 | element 4, asphere |
| 9 | -0.78559 | 0.042 | air | asphere |
| 10 | 18.8104 | 0.645 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.21673 | 0.35 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.282 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.270846 | -3.70977E-02 | -1.55611E-01 | 4.38861E-01 | -7.85688E-01 | -1.10184E+00 | 8.55185E-02 | 0 |
| 3 | 16.319 | -2.82166E-01 | -3.0827E-01 | 2.43126E-01 | -2.42846E-01 | -3.22216E-02 | -1.22676E-01 | 0 |
| 4 | 3.58687 | -6.63548E-01 | 8.77778E-01 | -8.98718E-01 | 1.10037E+00 | -1.00783E-01 | 7.84949E-02 | 0 |
| 5 | 20 | -3.16595E-01 | 4.65972E-01 | -2.69993E-01 | 2.02769E-01 | -6.55537E-02 | 4.88975E-02 | 0 |
| 6 | 18.0845 | 4.69327E-02 | -3.33287E-01 | 4.96787E-01 | 3.17823E-02 | -1.69026E+00 | 2.96067E+00 | -1.77202E+00 |
| 7 | -0.42985 | 2.87842E-01 | -2.48538E-02 | 3.76979E-02 | 6.80149E-01 | -5.15444E-01 | 3.60367E-02 | 0 |
| 8 | -0.939176 | 2.14938E-01 | -2.85728E-01 | 1.17665E+00 | -1.42442E+00 | 4.77988E-01 | 5.56508E-01 | -3.8487E-01 |
| 9 | -0.549475 | 1.48974E-01 | 7.53822E-02 | 1.66734E-02 | 6.54607E-02 | -5.52946E-02 | -2.36456E-02 | 5.69169E-02 |
| 10 | 1 | -2.39529E-01 | 1.0374E-01 | -4.96521E-02 | 1.21381E-02 | 5.31833E-03 | -4.75049E-04 | -6.22991E-04 |
| 11 | -5.51572 | -9.54901E-02 | 4.41261E-02 | -2.07573E-02 | 5.93182E-03 | -9.41511E-04 | 6.12254E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.71 | mm | 0.0108 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.35 | mm | 0.0188 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.68 | mm | 0.0294 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.69 | mm | 0.0135 | printed | TABLE-US-00033 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -26.7 | mm | 0.214 | printed | TABLE-US-00033 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.49 | mm | 0.0199 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
