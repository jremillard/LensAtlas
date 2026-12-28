# Wide-angle lens, 5 elements, 1.58 mm, f/2

- lens: US10459199B2/embodiment-2
- source: US10459199B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.58
- f_number: 2
- half_field_deg: 84
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Five-piece optical lens system
with a wide field of view". It has 5 elements and 8 aspheric surfaces. The focal length is 1.58 mm
at f/2, with a half field of 84 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 84.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 23.865 | 0.772 | 1.73 / 54.7 | element 1 |
| 3 | 2.906 | 1.576 | air |  |
| 4 | -8.605 | 2.087 | 1.65 / 21.4 | element 2, asphere |
| 5 | -4.03 | 0.819 | air | asphere |
| 6 | infinity | 0.292 | air | stop |
| 7 | 3.042 | 1.364 | 1.544 / 56 | element 3, asphere |
| 8 | -1.649 | 0.271 | air | asphere |
| 9 | -0.536 | 0.46 | 1.65 / 21.4 | element 4, asphere |
| 10 | -1.151 | 0.048 | air | asphere |
| 11 | 1.44 | 1.076 | 1.544 / 56 | element 5, asphere |
| 12 | 100.001 | 0.579 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 0.637 | air |  |
| 15 | infinity | 0.4 | 1.517 / 64.2 |  |
| 16 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | -13.999 | 2.7567E-03 | -1.6497E-03 | 1.3481E-04 | 3.763E-06 | -2.0582E-06 | 1.7305E-07 |
| 5 | -14.878 | -1.3001E-02 | 1.4114E-03 | -3.0746E-05 | 3.3094E-06 | -4.0263E-06 | 4.6699E-07 |
| 7 | -21.017 | 9.2974E-02 | -1.0204E-01 | 1.1967E-01 | -1.7932E-01 | 1.5787E-01 | -6.6311E-02 |
| 8 | -2.906 | -1.1179E-01 | 5.2365E-02 | -7.9011E-02 | 2.2534E-02 | 1.6631E-02 | -8.9708E-03 |
| 9 | -2.1719 | -1.3549E-01 | 2.2614E-01 | -1.4091E-01 | 3.1965E-02 | -3.4471E-03 | 2.81E-03 |
| 10 | -4.0726 | -3.9704E-02 | 6.1901E-02 | 2.6232E-03 | -2.4558E-03 | -3.586E-03 | 1.2434E-03 |
| 11 | -6.1329 | -5.1928E-03 | 8.0771E-03 | -5.6294E-03 | 1.2269E-03 | -1.7418E-05 | -2.84E-05 |
| 12 | -496.39 | 3.0019E-02 | -1.0642E-02 | 8.8311E-04 | -1.0344E-04 | 3.4817E-05 | -7.787E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.58 | mm | 0.00632 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.59 | mm | 0.0367 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.81 | mm | 0.0785 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.18 | mm | 0.0174 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.17 | mm | 0.0174 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.67 | mm | 0.0214 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated -2.18801): the other elements and embodiment 1's fe4
  agree; rows R9/R10/d9 give -2.188 against printed -2.17 (about 1%).
