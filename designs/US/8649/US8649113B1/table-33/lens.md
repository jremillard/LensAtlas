# Miniature camera lens, 5 elements, 3.22 mm, f/2.2

- lens: US8649113B1/table-33
- source: US8649113B1
- example: Table 33, TABLE-US-00033 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.22
- f_number: 2.2
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.22 mm at f/2.2, with a
half field of 41.5 degrees.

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
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.105 | air | stop |
| 2 | 1.707 | 0.23 | 1.542 / 62.9 | element 1, asphere |
| 3 | 1.234 | 0.05 | air | asphere |
| 4 | 1.435 | 0.635 | 1.544 / 55.9 | element 2, asphere |
| 5 | -25.12 | 0.194 | air | asphere |
| 6 | 32.147 | 0.35 | 1.634 / 23.8 | element 3, asphere |
| 7 | 3.914 | 0.309 | air | asphere |
| 8 | -3.659 | 0.753 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.694 | 0.05 | air | asphere |
| 10 | 4.833 | 0.442 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.675 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.473 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -13.438 | 1.8962E-01 | -4.3718E-01 | 6.7596E-01 | -7.8876E-01 | 3.9825E-01 | -3.2414E-02 |
| 3 | -1.6377 | -2.7326E-01 | 3.9845E-01 | -8.1425E-01 | 6.8054E-01 | -3.1277E-01 | 1.1884E-01 |
| 4 | -3.9236 | -5.4267E-02 | 6.1122E-02 | -9.4529E-03 | -7.4291E-01 | 9.8129E-01 | -3.3914E-01 |
| 5 | -50 | -2.2089E-01 | -7.4572E-02 | 2.4927E-01 | -5.2114E-01 | 5.6979E-01 | -2.5868E-01 |
| 6 | -1 | -3.881E-01 | -3.1866E-02 | -1.0783E-01 | 7.4866E-01 | -5.0933E-01 | 0 |
| 7 | -33.945 | -8.8513E-02 | -5.1064E-02 | 1.5863E-01 | -7.3779E-02 | 4.6605E-03 | 0 |
| 8 | -0.3525 | 4.1149E-02 | 9.8659E-02 | -2.5003E-01 | 2.4539E-01 | -1.1291E-01 | 1.9543E-02 |
| 9 | -3.8853 | -1.9774E-01 | 2.193E-01 | -1.6975E-01 | 6.7535E-02 | 6.1182E-03 | -6.016E-03 |
| 10 | -2.6656 | -1.2852E-01 | 7.1874E-04 | 9.8668E-03 | -6.4428E-04 | -1.2778E-04 | -8.7956E-06 |
| 11 | -5.2666 | -8.7133E-02 | 2.7582E-02 | -7.6835E-03 | 1.1928E-03 | -8.5098E-05 | 3.6807E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.22 | mm | 0.0129 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.91 | mm | 0.0793 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.52 | mm | 0.0202 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.06 | mm | 0.0565 | printed | TABLE-US-00033 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.44 | mm | 0.0115 | printed | TABLE-US-00033 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.53 | mm | 0.0122 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
