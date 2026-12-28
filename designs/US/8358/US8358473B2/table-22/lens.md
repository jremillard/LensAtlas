# Miniature camera lens, 4 elements, 3.42 mm, f/2.85

- lens: US8358473B2/table-22
- source: US8358473B2
- example: Table 22, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.42
- f_number: 2.85
- half_field_deg: 33.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens for image pickup". It
has 4 elements and 8 aspheric surfaces. The focal length is 3.42 mm at f/2.85, with a half field of
33.3 degrees.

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
- Half field: 33.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3579 | 0.542 | 1.544 / 55.9 | element 1, asphere |
| 2 | 22.8913 | 0.042 | air | asphere |
| 3 | infinity | 0.016 | air | stop |
| 4 | 2.47949 | 0.231 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.20574 | 0.545 | air | asphere |
| 6 | -2.76161 | 0.546 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.22742 | 0.542 | air | asphere |
| 8 | 1.13475 | 0.6 | 1.535 / 56.3 | element 4, asphere |
| 9 | 1.06066 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.228 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.0296124 | 2.77385E-02 | 5.02042E-02 | -2.93692E-02 | 1.01766E-01 | 0 | 0 |
| 2 | -90 | 5.31752E-02 | 1.03699E-01 | -1.92632E-01 | 6.1267E-02 | 0 | 0 |
| 4 | -31.853 | 7.67451E-02 | -3.0196E-01 | 4.30269E-01 | -7.56449E-01 | 0 | 0 |
| 5 | 1.18475 | -2.87424E-01 | 2.32969E-01 | -6.88366E-01 | 4.39077E-01 | -3.90517E-01 | 0 |
| 6 | -2.21556 | -2.26762E-01 | 1.59884E-01 | -3.38367E-01 | 3.13744E-01 | 9.06079E-02 | 0 |
| 7 | -0.025147 | -4.06988E-01 | 4.55409E-01 | -4.62874E-01 | 1.90065E-01 | 0 | 0 |
| 8 | -3.49405 | -2.47203E-01 | 1.05586E-01 | -2.10892E-02 | 4.64582E-04 | 6.98447E-04 | -9.27712E-05 |
| 9 | -3.25124 | -1.65013E-01 | 7.15536E-02 | -2.58394E-02 | 6.2692E-03 | -9.89401E-04 | 8.08507E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.42 | mm | 0.0137 | printed | TABLE-US-00022 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00022 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.89 | mm | 0.0311 | printed | TABLE-US-00022 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.56 | mm | 0.124 | printed | TABLE-US-00022 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 16.69 | mm | 0.134 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
