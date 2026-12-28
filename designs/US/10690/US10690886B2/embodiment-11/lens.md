# Miniature camera lens, 7 elements, 4.32 mm, f/1.56

- lens: US10690886B2/embodiment-11
- source: US10690886B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.32
- f_number: 1.56
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal length
is 4.32 mm at f/1.56, with a half field of 38.7 degrees.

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
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.56 | air | stop |
| 2 | 1.868 | 0.605 | 1.545 / 56 | element 1, asphere |
| 3 | 4.355 | 0.099 | air | asphere |
| 4 | 2.849 | 0.23 | 1.669 / 19.4 | element 2, asphere |
| 5 | 1.837 | 0.336 | air | asphere |
| 6 | infinity | -0.213 | air |  |
| 7 | 2.711 | 0.5 | 1.544 / 56 | element 3, asphere |
| 8 | 10.257 | 0.076 | air | asphere |
| 9 | infinity | 0.314 | air |  |
| 10 | 7.974 | 0.309 | 1.669 / 19.4 | element 4, asphere |
| 11 | 5.772 | 0.218 | air | asphere |
| 12 | 100 | 0.338 | 1.587 / 32.3 | element 5, asphere |
| 13 | 5.137 | 0.13 | air | asphere |
| 14 | 1.981 | 0.443 | 1.564 / 41.2 | element 6, asphere |
| 15 | -100 | 0.384 | air | asphere |
| 16 | 3.826 | 0.36 | 1.544 / 56 | element 7, asphere |
| 17 | 1.299 | 0.5 | air | asphere |
| 18 | infinity | 0.21 | 1.517 / 64.2 |  |
| 19 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.31266 | 1.2444E-03 | 6.4151E-03 | -4.9901E-03 | 2.8172E-03 | -3.3543E-03 | 1.3617E-03 | 0 |
| 3 | 8.0848 | -6.4948E-02 | 1.6207E-01 | -2.5491E-01 | 1.7436E-01 | -5.3623E-02 | 6.6142E-03 | 0 |
| 4 | -27.518 | -2.5073E-02 | 2.2089E-01 | -4.4071E-01 | 3.6633E-01 | -1.3158E-01 | 1.6561E-02 | 0 |
| 5 | -12.494 | 4.099E-02 | 1.3173E-01 | -3.1279E-01 | 2.2985E-01 | -4.4975E-02 | -5.8835E-03 | 0 |
| 7 | -6.5584 | -4.3069E-02 | 1.3203E-01 | -1.2548E-01 | -7.9439E-03 | 6.117E-02 | -1.845E-02 | 0 |
| 8 | 52.001 | -6.5122E-02 | 5.4374E-02 | -9.9357E-02 | 1.0568E-01 | -7.078E-02 | 2.1027E-02 | 0 |
| 10 | 4.0508 | -1.5798E-01 | 1.7549E-01 | -6.2656E-01 | 1.0923E+00 | -1.0481E+00 | 5.1905E-01 | -1.0249E-01 |
| 11 | 9.1591 | -1.0365E-01 | 2.7919E-02 | -1.1819E-01 | 1.4111E-01 | -9.6268E-02 | 3.4908E-02 | -4.3368E-03 |
| 12 | -90 | -5.7084E-02 | 1.0675E-01 | -2.9938E-02 | -9.6571E-02 | 1.0194E-01 | -4.4682E-02 | 7.3838E-03 |
| 13 | -29.279 | -2.6978E-01 | 2.4321E-01 | -8.1365E-02 | -4.15E-03 | 8.0896E-03 | -1.472E-03 | 5.6492E-05 |
| 14 | -1.6568 | -1.1793E-01 | 3.8362E-02 | -8.3772E-02 | 1.2626E-01 | -1.1466E-01 | 5.9719E-02 | -1.7329E-02 |
| 15 | 90 | 1.185E-01 | -1.2257E-01 | 1.0401E-02 | 5.1439E-02 | -4.7628E-02 | 2.1002E-02 | -4.9973E-03 |
| 16 | -13.808 | -4.2666E-01 | 3.3655E-01 | -1.9857E-01 | 8.8029E-02 | -2.6057E-02 | 4.8843E-03 | -5.5585E-04 |
| 17 | -7.1366 | -2.0832E-01 | 1.5108E-01 | -8.0431E-02 | 2.9512E-02 | -7.1023E-03 | 1.0816E-03 | -9.9502E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | 0 | 0 |
| 14 | 2.6048E-03 | -1.5801E-04 |
| 15 | 6.1117E-04 | -3.008E-05 |
| 16 | 3.5073E-05 | -9.4214E-07 |
| 17 | 5.0182E-06 | -1.0595E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.32 | mm | 0.0173 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.53 | mm | 0.0442 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.51 | mm | 0.0681 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.62 | mm | 0.053 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -33.1 | mm | 0.265 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.24 | mm | 0.0739 | printed | TABLE-US-00030 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.45 | mm | 0.0276 | printed | TABLE-US-00030 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.81 | mm | 0.0305 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
