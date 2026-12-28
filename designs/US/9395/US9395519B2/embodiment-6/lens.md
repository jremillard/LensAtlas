# Miniature camera lens, 6 elements, 5.09 mm, f/2.05

- lens: US9395519B2/embodiment-6
- source: US9395519B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.09
- f_number: 2.05
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 5.09 mm at f/2.05, with a half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.395 | air | stop |
| 2 | 2.066 | 0.481 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.05 | 0.22 | air | asphere |
| 4 | 4.189 | 0.536 | 1.544 / 55.9 | element 2, asphere |
| 5 | -6.048 | 0.05 | air | asphere |
| 6 | -9.576 | 0.322 | 1.639 / 23.5 | element 3, asphere |
| 7 | 4.001 | 0.415 | air | asphere |
| 8 | 21.87 | 0.8 | 1.639 / 23.5 | element 4, asphere |
| 9 | 30.125 | 0.539 | air | asphere |
| 10 | 6.152 | 0.724 | 1.544 / 55.9 | element 5, asphere |
| 11 | -2.206 | 0.332 | air | asphere |
| 12 | -2.715 | 0.43 | 1.544 / 55.9 | element 6, asphere |
| 13 | 2.35 | 0.6 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.392 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.44801 | -1.2204E-02 | -2.2567E-03 | -3.0392E-03 | 1.3542E-03 | 0 | 0 |
| 3 | 7.0126 | -4.2678E-02 | -8.5705E-03 | 6.3871E-03 | 0 | 0 | 0 |
| 4 | -42.914 | 1.6566E-02 | -7.4744E-02 | 5.3438E-02 | -1.486E-02 | 0 | 0 |
| 5 | -37.07 | -2.2633E-02 | -1.7651E-02 | -6.4789E-03 | 1.0427E-02 | -3.7063E-03 | 0 |
| 6 | -89.992 | 1.8004E-02 | 1.2179E-02 | -5.3442E-02 | 3.6053E-02 | -6.7525E-03 | 0 |
| 7 | 4.5837 | -6.0195E-03 | 2.5721E-02 | -3.2083E-02 | 1.2864E-02 | 0 | 0 |
| 8 | 67.878 | -5.8345E-02 | 2.6571E-02 | -7.7902E-03 | 2.8116E-04 | 0 | 0 |
| 9 | -39.939 | -6.4335E-02 | 1.947E-02 | -4.3003E-03 | 1.5887E-03 | -2.4261E-04 | 0 |
| 10 | -90 | 1.9084E-02 | -1.5128E-02 | 3.8619E-03 | -1.8349E-03 | 4.149E-04 | -2.8595E-05 |
| 11 | -8.7895 | 2.2891E-02 | 1.9838E-02 | -1.4747E-02 | 3.6089E-03 | -3.9937E-04 | 1.6842E-05 |
| 12 | -0.18394 | 9.9049E-03 | 8.8569E-04 | 9.3972E-04 | -1.987E-04 | 1.1865E-05 | 0 |
| 13 | -14.255 | -2.9962E-02 | 7.3102E-03 | -1.5144E-03 | 1.7208E-04 | -9.6939E-06 | 2.1755E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.09 | mm | 0.0204 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.14 | mm | 0.0571 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.63 | mm | 0.037 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.38 | mm | 0.035 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 120.35 | mm | 0.963 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.08 | mm | 0.0246 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.25 | mm | 0.018 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
