# Miniature camera lens, 5 elements, 4.17 mm, f/2.45

- lens: US10215955B2/embodiment-4
- source: US10215955B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.17
- f_number: 2.45
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
system, imaging apparatus and electronic device". It has 5 elements and 8 aspheric surfaces. The
focal length is 4.17 mm at f/2.45, with a half field of 42.5 degrees.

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
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.477 | 0.51 | 1.544 / 55.9 | element 1, asphere |
| 2 | 8.442 | 0.242 | air | asphere |
| 3 | infinity | 0.143 | air | stop |
| 4 | -6.647 | 0.77 | 1.804 / 46.5 | element 2 |
| 5 | -3.755 | 0.04 | air |  |
| 6 | -49.674 | 0.97 | 1.66 / 20.4 | element 3, asphere |
| 7 | 8.242 | 0.346 | air | asphere |
| 8 | -3.31 | 1.356 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.621 | 0.222 | air | asphere |
| 10 | 3.265 | 1.12 | 1.639 / 23.5 | element 5, asphere |
| 11 | 1.456 | 0.8 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.264 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.2828 | -8.8823E-03 | -6.6797E-03 | -7.1591E-04 | -7.7695E-04 | -2.5217E-03 | 0 | 0 |
| 2 | -4.9816 | -4.8034E-03 | -1.0018E-02 | 2.3183E-04 | -9.9628E-03 | 3.4452E-03 | 0 | 0 |
| 6 | -12.795 | -4.697E-02 | -8.5488E-03 | 4.309E-04 | -7.0653E-03 | 5.5299E-04 | 0 | 0 |
| 7 | 6.3345 | -1.8392E-02 | -2.0364E-03 | 1.8137E-03 | -1.1053E-03 | 1.6543E-04 | 0 | 0 |
| 8 | -9.1283 | -1.5353E-02 | -1.1712E-02 | 1.7702E-02 | -7.1379E-03 | 1.5363E-03 | -1.417E-04 | 0 |
| 9 | -1.0546 | -8.7797E-02 | 1.0883E-01 | -9.4654E-02 | 5.2531E-02 | -1.7763E-02 | 3.3105E-03 | -2.5191E-04 |
| 10 | -38.464 | -4.6276E-02 | 1.3764E-03 | 7.5885E-03 | -3.8364E-03 | 8.6654E-04 | -9.6724E-05 | 4.3211E-06 |
| 11 | -4.0852 | -4.5743E-02 | 1.3824E-02 | -2.6807E-03 | 3.1742E-04 | -2.2735E-05 | 9.0067E-07 | -1.512E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.17 | mm | 0.0167 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.26 | mm | 0.0501 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.59 | mm | 0.0767 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.64 | mm | 0.0851 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.56 | mm | 0.0365 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.43 | mm | 0.0434 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
