# Miniature camera lens, 4 elements, 2.59 mm, f/2.4

- lens: US9904034B2/embodiment-1
- source: US9904034B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.59
- f_number: 2.4
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
image capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 2.59 mm at f/2.4, with a half field of 32.5 degrees.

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
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.111 | air | stop |
| 2 | 1.227 | 0.405 | 1.544 / 56 | element 1, asphere |
| 3 | 8.624 | 0.384 | air | asphere |
| 4 | -1.904 | 0.363 | 1.66 / 20.4 | element 2, asphere |
| 5 | -9.68 | 0.449 | air | asphere |
| 6 | -6.61 | 0.507 | 1.544 / 56 | element 3, asphere |
| 7 | -0.728 | 0.104 | air | asphere |
| 8 | 2.037 | 0.37 | 1.544 / 56 | element 4, asphere |
| 9 | 0.605 | 0.5 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.272 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.56977 | 4.0621E-02 | 2.7381E-02 | -6.1802E-02 | -5.9164E-01 | 0 | 0 | 0 |
| 3 | -90 | -5.9461E-02 | -2.4539E-01 | -4.3001E-02 | -1.0261E+00 | 0 | 0 | 0 |
| 4 | 5.1726 | -2.3752E-01 | -2.8608E-01 | 4.2319E-01 | -4.3566E+00 | 8.9928E+00 | 0 | 0 |
| 5 | -4.8144 | -1.4837E-01 | 5.1023E-02 | -6.0251E-01 | 1.1833E+00 | -1.0829E+00 | 8.5499E-01 | 0 |
| 6 | 37.536 | 1.368E-01 | -3.2035E-01 | 3.8645E-01 | -1.6415E-01 | -1.7047E-01 | 1.1964E-01 | 0 |
| 7 | -4.0602 | -2.41E-01 | 3.9719E-01 | -7.8259E-01 | 1.4077E+00 | -1.2771E+00 | 5.2563E-01 | -7.8926E-02 |
| 8 | -9.5031 | -2.6306E-01 | -2.0486E-02 | 3.9583E-01 | -3.8489E-01 | 1.7578E-01 | -4.0892E-02 | 3.8279E-03 |
| 9 | -3.7613 | -2.4718E-01 | 1.8698E-01 | -1.1059E-01 | 4.3786E-02 | -6.7643E-03 | -1.023E-03 | 2.9616E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.59 | mm | 0.0104 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.58 | mm | 0.0206 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.66 | mm | 0.0293 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.46 | mm | 0.0117 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.74 | mm | 0.0139 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
