# Miniature camera lens, 5 elements, 3.45 mm, f/1.85

- lens: US9250420B2/embodiment-11
- source: US9250420B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.45
- f_number: 1.85
- half_field_deg: 40.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The
focal length is 3.45 mm at f/1.85, with a half field of 40.4 degrees.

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
- Half field: 40.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop |
| 2 | 1.741 | 0.44 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.216 | 0.069 | air | asphere |
| 4 | infinity | 0.184 | air |  |
| 5 | 3.844 | 0.496 | 1.544 / 55.9 | element 2, asphere |
| 6 | -3.122 | 0.039 | air | asphere |
| 7 | -17.465 | 0.313 | 1.64 / 23.3 | element 3, asphere |
| 8 | 4.856 | 0.529 | air | asphere |
| 9 | -1.175 | 0.529 | 1.544 / 55.9 | element 4, asphere |
| 10 | -0.911 | 0.039 | air | asphere |
| 11 | 2.148 | 0.714 | 1.64 / 23.3 | element 5, asphere |
| 12 | 1.165 | 0.784 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.93942 | -3.1211E-02 | 1.5483E-01 | -5.4602E-01 | 8.5978E-01 | -6.8494E-01 | 1.9532E-01 | 0 |
| 3 | -2.1943 | -4.9362E-02 | -5.0574E-02 | -1.8135E-01 | 3.1746E-01 | -4.2205E-01 | 2.1909E-01 | 0 |
| 5 | -36.002 | -1.9818E-02 | -4.0772E-01 | 8.8567E-01 | -2.1175E+00 | 2.1624E+00 | -7.0794E-01 | 0 |
| 6 | 0.99982 | -1.6568E-01 | 2.6401E-01 | -7.6555E-01 | 9.123E-01 | -3.9415E-01 | 3.8054E-02 | 0 |
| 7 | -41.842 | -1.2699E-01 | 5.3293E-01 | -1.5565E+00 | 2.6215E+00 | -2.399E+00 | 1.1137E+00 | -2.1676E-01 |
| 8 | -1.0709 | -2.4064E-03 | 6.6519E-02 | -1.2509E-01 | 9.0123E-02 | -1.8427E-02 | -1.3396E-02 | 5.8233E-03 |
| 9 | -2.3808 | 7.2122E-03 | -2.2149E-01 | 5.4451E-01 | -3.9051E-01 | 1.1739E-01 | -1.2923E-02 | 0 |
| 10 | -3.2379 | -2.374E-01 | 2.7448E-01 | -3.1416E-01 | 3.6311E-01 | -2.0978E-01 | 5.5687E-02 | -5.5837E-03 |
| 11 | -3.6312 | -1.0153E-01 | 6.6692E-02 | -2.8969E-02 | 8.0387E-03 | -1.34E-03 | 1.2194E-04 | -4.6909E-06 |
| 12 | -5.9618 | -4.5279E-02 | 2.0128E-02 | -6.476E-03 | 1.2752E-03 | -1.4676E-04 | 9.1569E-06 | -2.5504E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.45 | mm | 0.0138 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.25 | mm | 0.09 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.25 | mm | 0.026 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.91 | mm | 0.0473 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.37 | mm | 0.035 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.55 | mm | 0.0444 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
