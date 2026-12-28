# Miniature camera lens, 5 elements, 3.51 mm, f/2.07

- lens: US8786962B2/embodiment-2
- source: US8786962B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.51
- f_number: 2.07
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing system". It has
5 elements and 10 aspheric surfaces. The focal length is 3.51 mm at f/2.07, with a half field of
38.6 degrees.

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
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.21 | air | stop |
| 2 | 1.61506 | 0.479 | 1.544 / 55.9 | element 1, asphere |
| 3 | 5.0174 | 0.229 | air | asphere |
| 4 | 3.5858 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.84347 | 0.16 | air | asphere |
| 6 | 5.1562 | 0.385 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.72901 | 0.368 | air | asphere |
| 8 | -0.74795 | 0.28 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.967 | 0.155 | air | asphere |
| 10 | 2.37773 | 1.14 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.75901 | 0.6 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 |  |
| 13 | infinity | 0.394 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.204445 | -1.41905E-02 | 5.18938E-02 | -1.57521E-01 | 2.12744E-01 | -1.79604E-01 | 1.00132E-02 | 0 |
| 3 | -17.3519 | -1.12004E-01 | 1.0026E-01 | -1.8573E-01 | 4.56712E-02 | 3.43907E-03 | -1.43639E-02 | 0 |
| 4 | -51.9844 | -3.36761E-01 | 3.87542E-01 | -4.79941E-01 | 2.73041E-01 | -7.06358E-03 | 9.19082E-03 | 0 |
| 5 | -15.382 | -1.89393E-01 | 2.35298E-01 | -1.6299E-01 | 4.21936E-02 | -6.04845E-03 | 1.79638E-03 | 0 |
| 6 | -32.8507 | -7.43112E-02 | -3.12917E-02 | 1.72538E-01 | -6.21268E-02 | -2.77763E-01 | 3.45269E-01 | -1.53039E-01 |
| 7 | -8.59775 | -2.152E-02 | -8.67092E-02 | 1.11515E-01 | 2.56327E-02 | -3.25574E-02 | 5.10174E-05 | 0 |
| 8 | -2.43972 | 1.26509E-01 | -3.98881E-01 | 4.81619E-01 | -1.41615E-01 | -2.75331E-03 | -1.04804E-02 | 2.44226E-03 |
| 9 | -0.70772 | 1.99509E-01 | -1.14438E-01 | 4.48622E-02 | 6.27502E-02 | -7.4289E-03 | -2.1982E-02 | 5.99811E-03 |
| 10 | -23.4893 | -1.46016E-01 | 4.54654E-02 | -1.56447E-02 | 2.74964E-03 | 8.66152E-04 | -5.56226E-05 | -5.24432E-05 |
| 11 | -8.16902 | -5.82103E-02 | 1.93389E-02 | -6.54035E-03 | 1.34373E-03 | -1.53336E-04 | 7.16877E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.51 | mm | 0.014 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.17 | mm | 0.0334 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.27 | mm | 0.0502 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.34 | mm | 0.0267 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.3 | mm | 0.0824 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -35.42 | mm | 0.283 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
