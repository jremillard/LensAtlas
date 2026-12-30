# Miniature camera lens, 6 elements, 3.42 mm, f/1.7

- lens: US9411131B2/embodiment-7
- source: US9411131B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.42
- f_number: 1.7
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.42 mm at
f/1.7, with a half field of 35 degrees.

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
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.2866 | 0.469119 | 1.565 / 58 | element 1, asphere |
| 2 | -5.99538 | 0.05 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 1.76211 | 0.3 | 1.583 / 30.2 | element 2, asphere |
| 5 | 1.43853 | 0.640983 | air | asphere |
| 6 | -4.76534 | 0.3 | 1.607 / 26.6 | element 3, asphere |
| 7 | 4.1608 | 0.05 | air | asphere |
| 8 | 3.57443 | 0.978416 | 1.565 / 58 | element 4, asphere |
| 9 | -6.73755 | 0.189064 | air | asphere |
| 10 | -2.10986 | 0.78978 | 1.565 / 58 | element 5, asphere |
| 11 | -1.1401 | 0.05 | air | asphere |
| 12 | 1.16736 | 0.519417 | 1.565 / 54.5 | element 6, asphere |
| 13 | 0.78985 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.756036 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 12.466473 | 1.89736E-02 | -2.36261E-02 | 6.05381E-03 | -3.53279E-03 | 0 | 0 |
| 2 | -50 | 2.07038E-02 | -2.14762E-02 | 3.51469E-03 | 1.39755E-04 | 0 | 0 |
| 4 | -5.0659 | -1.08458E-02 | 6.86963E-03 | -1.95561E-02 | 1.64355E-02 | 0 | 0 |
| 5 | -4.806836 | -2.96702E-02 | -2.15468E-02 | -7.60562E-03 | 1.6502E-03 | 0 | 0 |
| 6 | 8.283914 | -7.08836E-02 | -2.75883E-02 | -2.86113E-02 | -7.25414E-03 | 0 | 0 |
| 7 | -33.99858 | -2.02957E-02 | 6.76633E-04 | -8.97272E-04 | -6.57999E-05 | 0 | 0 |
| 8 | -20.538144 | -1.77104E-02 | 5.14043E-03 | 3.98472E-03 | -1.89812E-03 | 0 | 0 |
| 9 | -20.871821 | 1.79039E-02 | -1.03788E-02 | -1.18451E-03 | -2.56206E-04 | 0 | 0 |
| 10 | -16.561281 | 1.97141E-03 | 1.10928E-02 | -5.13939E-03 | -6.88328E-04 | 5.56875E-04 | -6.46369E-05 |
| 11 | -2.333164 | -3.34938E-02 | 4.34909E-03 | -1.06711E-03 | 6.17426E-04 | 5.40237E-04 | -1.27675E-04 |
| 12 | -3.517746 | -3.66543E-02 | 7.59381E-03 | 3.73524E-04 | -8.93901E-04 | 1.88845E-04 | -1.19886E-05 |
| 13 | -3.031012 | -4.76207E-02 | 1.56733E-02 | -3.60832E-03 | 1.10151E-04 | 4.77665E-05 | -4.02102E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4197 | mm | 0.0137 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.048 | mm | 0.0404 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -20.403 | mm | 0.163 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.614 | mm | 0.0289 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.28 | mm | 0.0342 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.392 | mm | 0.0271 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.589 | mm | 0.0687 | printed | TABLE-US-00018 or the text next to it |
| ih | image height of the chief ray, magnitude | 35 deg | 2.392 | mm | 0.0478 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A12, A14 of surfaces 8, 10, 11
  are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih` (calculated 2.31209): the printed height is that without distortion.
