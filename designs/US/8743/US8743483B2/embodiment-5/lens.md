# Miniature camera lens, 6 elements, 3.21 mm, f/1.95

- lens: US8743483B2/embodiment-5
- source: US8743483B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.21
- f_number: 1.95
- half_field_deg: 39.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.21 mm at f/1.95, with a half field of
39.6 degrees.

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
- Half field: 39.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.018 | 0.24 | 1.65 / 21.4 | element 1, asphere |
| 2 | 1.59 | 0.236 | air | asphere |
| 3 | infinity | -0.182 | air | stop |
| 4 | 1.606 | 0.466 | 1.592 / 68.4 | element 2, asphere |
| 5 | -28.043 | 0.621 | air | asphere |
| 6 | -2.519 | 0.309 | 1.65 / 21.4 | element 3, asphere |
| 7 | -5.508 | 0.15 | air | asphere |
| 8 | 2.569 | 0.432 | 1.544 / 55.9 | element 4, asphere |
| 9 | 3.448 | 0.175 | air | asphere |
| 10 | 24.905 | 0.362 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.851 | 0.198 | air | asphere |
| 12 | 4.919 | 0.502 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.972 | 0.4 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.1714 | -6.0455E-02 | -3.0128E-02 | 2.5953E-02 | -8.6217E-02 | 1.0964E-01 | -4.2892E-02 | 0 |
| 2 | -0.6706 | -1.5974E-01 | -2.6528E-02 | 9.8189E-02 | -2.2381E-01 | 2.956E-01 | -1.4118E-01 | 0 |
| 4 | -1.508 | -1.6535E-02 | 2.0884E-02 | -1.1368E-02 | 6.2743E-02 | -7.026E-02 | 0 | 0 |
| 5 | -20 | -2.5877E-02 | 1.7314E-02 | -5.9402E-02 | 1.1582E-01 | -1.1168E-01 | 0 | 0 |
| 6 | 3.4387 | -6.4063E-02 | -1.111E-02 | -1.4835E-01 | 6.4215E-01 | -5.6528E-01 | 1.2352E-01 | 0 |
| 7 | -3.655 | -9.3251E-02 | -1.4043E-01 | 2.5564E-01 | -7.3252E-02 | 1.0176E-02 | -6.1412E-03 | 0 |
| 8 | -2.0083 | -4.508E-02 | -1.5645E-01 | 1.2483E-01 | -2.0172E-02 | -1.733E-02 | 5.3084E-03 | 0 |
| 9 | -20 | 1.514E-01 | -3.481E-01 | 1.8567E-01 | 4.0567E-03 | -4.0837E-02 | 1.4307E-02 | -1.5352E-03 |
| 10 | -20 | 3.2559E-01 | -3.3689E-01 | 1.3214E-01 | -1.4549E-02 | -7.4634E-03 | 2.8278E-03 | -2.8423E-04 |
| 11 | -2.2457 | 4.3311E-01 | -2.7418E-01 | 7.9443E-02 | -8.1449E-03 | -1.0852E-03 | 3.0788E-04 | -1.7968E-05 |
| 12 | -0.66419 | -1.8491E-01 | 5.5484E-02 | 1.8697E-02 | -1.4721E-02 | 3.4374E-03 | -3.5194E-04 | 1.3199E-05 |
| 13 | -4.6486 | -1.3827E-01 | 9.1226E-02 | -4.0468E-02 | 1.1007E-02 | -1.8383E-03 | 1.7432E-04 | -7.1113E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.21 | mm | 0.0128 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -14.81 | mm | 0.118 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.58 | mm | 0.0206 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.45 | mm | 0.0596 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 15.8 | mm | 0.126 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.18 | mm | 0.0254 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.33 | mm | 0.0186 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
