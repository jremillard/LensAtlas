# Miniature camera lens, 6 elements, 4.32 mm, f/1.85

- lens: US10156702B2/embodiment-2
- source: US10156702B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.32
- f_number: 1.85
- half_field_deg: 36.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, imaging
apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is
4.32 mm at f/1.85, with a half field of 36.6 degrees.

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
- Half field: 36.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.427 | air | stop |
| 2 | 1.702 | 0.593 | 1.545 / 56 | element 1, asphere |
| 3 | 11.304 | 0.085 | air | asphere |
| 4 | 7.85 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 5 | 1.876 | 0.128 | air | asphere |
| 6 | 2.414 | 0.594 | 1.584 / 28.2 | element 3, asphere |
| 7 | -88.14 | 0.483 | air | asphere |
| 8 | -97.91 | 0.32 | 1.639 / 23.5 | element 4, asphere |
| 9 | 100 | 0.301 | air | asphere |
| 10 | -82.409 | 0.511 | 1.639 / 23.5 | element 5, asphere |
| 11 | 17.091 | 0.173 | air | asphere |
| 12 | 2.623 | 0.595 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.492 | 0.35 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.419 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.74127 | 1.5624E-02 | 3.5172E-03 | 7.3769E-03 | -1.8053E-02 | 1.2405E-02 | -4.3991E-03 | 0 |
| 3 | 16.771 | 2.8209E-02 | 2.5805E-02 | -1.2805E-01 | 1.1089E-01 | -3.5881E-02 | 2.1226E-03 | 0 |
| 4 | 13.882 | -5.696E-02 | 1.4272E-01 | -3.141E-01 | 3.2406E-01 | -1.5227E-01 | 2.6767E-02 | 0 |
| 5 | -2.3125 | -7.2785E-02 | 2.0129E-01 | -3.6523E-01 | 4.2242E-01 | -2.4223E-01 | 5.4284E-02 | 0 |
| 6 | 2.8181 | -7.2224E-02 | 1.0689E-01 | -2.356E-01 | 2.4796E-01 | -1.3032E-01 | 1.4399E-02 | 5.1923E-03 |
| 7 | 90 | -1.3998E-04 | -1.4465E-01 | 4.4135E-01 | -7.9713E-01 | 7.8649E-01 | -4.1353E-01 | 8.9332E-02 |
| 8 | -1 | -3.3927E-02 | -3.3277E-01 | 8.3931E-01 | -1.3248E+00 | 1.1644E+00 | -5.4586E-01 | 1.0427E-01 |
| 9 | -1 | 4.2102E-03 | -2.8905E-01 | 4.2125E-01 | -3.6771E-01 | 1.7113E-01 | -3.0149E-02 | 0 |
| 10 | -50 | 1.2628E-01 | -3.3977E-01 | 3.2586E-01 | -2.5523E-01 | 1.2156E-01 | -2.9659E-02 | 3.019E-03 |
| 11 | 19.315 | 4.3489E-02 | -6.5011E-02 | 2.1682E-02 | -4.4136E-03 | 1.0843E-03 | -2.0505E-04 | 1.4415E-05 |
| 12 | -5.3177 | -3.1354E-01 | 2.196E-01 | -1.0348E-01 | 3.2347E-02 | -6.0745E-03 | 6.1251E-04 | -2.5412E-05 |
| 13 | -6.3501 | -1.4896E-01 | 8.6436E-02 | -3.9818E-02 | 1.1737E-02 | -2.0368E-03 | 1.8637E-04 | -6.8268E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.32 | mm | 0.0173 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.79 | mm | 0.0303 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.03 | mm | 0.0322 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -77.42 | mm | 0.619 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -22.12 | mm | 0.177 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.81 | mm | 0.0625 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A16 of surfaces 9, 10, 11, 12
  are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
