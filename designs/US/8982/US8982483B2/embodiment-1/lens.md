# Miniature camera lens, 4 elements, 4.47 mm, f/2.82

- lens: US8982483B2/embodiment-1
- source: US8982483B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.47
- f_number: 2.82
- half_field_deg: 32.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.47 mm at f/2.82, with a
half field of 32.2 degrees.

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
- Half field: 32.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop |
| 2 | 1.92247 | 0.678 | 1.53 / 55.8 | element 1, asphere |
| 3 | -4.7509 | 0.323 | air | asphere |
| 4 | -1.73719 | 0.698 | 1.633 / 23.4 | element 2, asphere |
| 5 | -3.8451 | 0.601 | air | asphere |
| 6 | 12.2549 | 0.639 | 1.53 / 55.8 | element 3, asphere |
| 7 | -3.2674 | 0.769 | air | asphere |
| 8 | -0.61275 | 0.462 | 1.53 / 55.8 | element 4, asphere |
| 9 | -0.97824 | 0.3 | air | asphere |
| 10 | infinity | 0.2 | 1.516 / 64.1 |  |
| 11 | infinity | 0.476 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.84204 | -2.8263E-03 | -2.84401E-02 | -7.93381E-03 | -8.26703E-02 | -4.39349E-08 |
| 3 | 18.2053 | -4.64889E-02 | -7.72824E-02 | 4.01797E-02 | -2.84651E-02 | -8.03451E-08 |
| 4 | 0.574423 | 7.90065E-02 | -5.88125E-02 | 1.19258E-01 | -2.29108E-02 | -8.09628E-08 |
| 5 | 5.56985 | 8.33104E-02 | 7.34441E-03 | -1.36377E-02 | 4.25786E-02 | -1.15569E-02 |
| 6 | -20 | -2.47682E-02 | -2.36855E-02 | 7.64339E-03 | -5.22662E-03 | -1.56859E-03 |
| 7 | 0.517658 | -2.37726E-02 | -1.93456E-02 | 2.40815E-02 | -8.98897E-03 | 9.47315E-04 |
| 8 | -1.31508 | 5.57452E-02 | -4.86269E-03 | 3.15268E-03 | -1.09902E-03 | 2.88826E-05 |
| 9 | -1.78553 | 8.06527E-02 | -1.54248E-02 | -1.40563E-03 | 3.97302E-04 | -2.72688E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.47 | mm | 0.0179 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.68 | mm | 0.0214 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.74 | mm | 0.0459 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.94 | mm | 0.0395 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.51 | mm | 0.0441 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
