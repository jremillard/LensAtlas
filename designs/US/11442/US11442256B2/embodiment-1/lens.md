# Miniature camera lens, 5 elements, 5.52 mm, f/2.47

- lens: US11442256B2/embodiment-1
- source: US11442256B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.52
- f_number: 2.47
- half_field_deg: 22.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 5.52 mm at f/2.47, with a half field of 22.3 degrees.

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
- Half field: 22.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.436 | air | stop |
| 2 | 1.425 | 0.762 | 1.544 / 56 | element 1, asphere |
| 3 | 8.953 | 0.047 | air | asphere |
| 4 | -14.927 | 0.2 | 1.653 / 20.5 | element 2, asphere |
| 5 | -23.449 | 0.458 | air | asphere |
| 6 | infinity | 0.084 | air |  |
| 7 | -2.567 | 0.202 | 1.689 / 17.6 | element 3, asphere |
| 8 | -15.239 | 1.007 | air | asphere |
| 9 | -13.914 | 0.68 | 1.654 / 19.8 | element 4, asphere |
| 10 | -3.099 | 0.271 | air | asphere |
| 11 | -2.974 | 0.296 | 1.544 / 56 | element 5, asphere |
| 12 | 14.074 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.539 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.09197 | -1.637E-02 | 5.75E-02 | -1.864E-01 | 3.2327E-01 | -3.3535E-01 | 1.8277E-01 | -4.2461E-02 |
| 3 | 0 | 1.6879E-02 | 1.2021E-01 | -2.1646E-01 | 1.2241E-01 | -2.2083E-02 | -3.8747E-03 | 0 |
| 4 | 0 | 1.0856E-01 | 1.004E-01 | -1.1017E-01 | 3.8677E-02 | 2.767E-02 | -1.9094E-02 | 0 |
| 5 | 50.975 | 1.4382E-01 | -1.9027E-02 | 3.1551E-01 | -6.4596E-01 | 7.2729E-01 | -3.1057E-01 | 0 |
| 7 | -52.123 | 4.0795E-02 | 4.2014E-01 | -1.1671E+00 | 1.3011E+00 | -6.1341E-01 | 0 | 0 |
| 8 | 0 | 4.1781E-01 | -4.6802E-01 | 9.493E-01 | -1.7771E+00 | 1.8427E+00 | -7.6198E-01 | 0 |
| 9 | 18.511 | 2.1036E-03 | -2.7842E-03 | -4.3478E-02 | 5.4208E-02 | -4.1434E-02 | 1.8032E-02 | -2.9933E-03 |
| 10 | -0.40643 | 1.1523E-02 | -4.2281E-02 | 2.7968E-02 | -7.8068E-03 | -4.0798E-03 | 2.9851E-03 | -4.5343E-04 |
| 11 | -1 | -9.2092E-02 | -7.3795E-02 | 1.9835E-01 | -1.5732E-01 | 6.8181E-02 | -1.786E-02 | 2.7933E-03 |
| 12 | 0 | -1.2271E-01 | 1.1797E-02 | 6.3323E-02 | -6.071E-02 | 2.911E-02 | -8.1701E-03 | 1.2652E-03 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | -2.127E-04 |
| 12 | -8.3328E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.52 | mm | 0.0221 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.01 | mm | 0.0241 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -63.52 | mm | 0.508 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.51 | mm | 0.0361 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.95 | mm | 0.0476 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.49 | mm | 0.0359 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
