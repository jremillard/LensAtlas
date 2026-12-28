# Miniature camera lens, 4 elements, 3.52 mm, f/2.4

- lens: US8878975B2/embodiment-7
- source: US8878975B2
- example: Embodiment 7, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.52
- f_number: 2.4
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image optical lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.52 mm at f/2.4, with a half field
of 38.6 degrees.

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
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.22027 | 0.53 | 1.544 / 55.9 | element 1, asphere |
| 2 | -26.3036 | -0.001 | air | asphere |
| 3 | infinity | 0.035 | air | stop |
| 4 | -4.875 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 7.3669 | 0.2 | air | asphere |
| 6 | infinity | 0.463 | air |  |
| 7 | -2.21311 | 0.907 | 1.544 / 55.9 | element 3, asphere |
| 8 | -0.97707 | 0.26 | air | asphere |
| 9 | -10.199446 | 0.434 | 1.544 / 55.9 | element 4, asphere |
| 10 | 1.296378 | 0.5 | air | asphere |
| 11 | infinity | 0.11 | 1.517 / 64.2 |  |
| 12 | infinity | 0.431 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.504525 | 1.70606E-02 | -4.18171E-02 | 1.14426E-01 | -3.36457E-01 | 0 | 0 | 0 |
| 2 | -50 | -3.86387E-02 | 1.97377E-02 | -1.47013E-01 | 2.16789E-02 | 0 | 0 | 0 |
| 4 | -49.3579 | 1.80951E-01 | 3.54537E-03 | -8.22598E-02 | 2.12227E-01 | 5.46538E-02 | 0 | 0 |
| 5 | 91.2119 | 3.27984E-01 | -1.41572E-01 | 2.62025E-01 | 0 | 0 | 0 | 0 |
| 7 | 3.21606 | -1.90543E-02 | -3.70935E-02 | -3.48385E-02 | -2.12606E-01 | 4.314E-01 | -7.78707E-02 | -4.34666E-01 |
| 8 | -3.96445 | -1.51522E-01 | 9.91963E-02 | -4.58362E-02 | -1.15653E-02 | 1.30139E-02 | 2.85332E-03 | -3.55032E-03 |
| 9 | 22.2093 | -7.22113E-02 | 3.04849E-02 | -1.8333E-03 | -5.23816E-04 | -1.20641E-04 | 4.45191E-05 | -1.52191E-06 |
| 10 | -8.80037 | -7.37793E-02 | 2.9347E-02 | -8.53251E-03 | 1.31579E-03 | -2.91718E-05 | -1.88008E-05 | 1.70109E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.52 | mm | 0.0141 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.16 | mm | 0.0173 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.55 | mm | 0.0364 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.55 | mm | 0.0204 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.09 | mm | 0.0167 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
