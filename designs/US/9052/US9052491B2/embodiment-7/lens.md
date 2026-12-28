# Miniature camera lens, 5 elements, 5.01 mm, f/1.85

- lens: US9052491B2/embodiment-7
- source: US9052491B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.01
- f_number: 1.85
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 5.01 mm at f/1.85, with a half field of
37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.555 | air | stop |
| 2 | 1.84 | 0.873 | 1.544 / 55.9 | element 1, asphere |
| 3 | 17.644 | 0.05 | air | asphere |
| 4 | 10.784 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.291 | 0.502 | air | asphere |
| 6 | 35.3 | 0.475 | 1.544 / 55.9 | element 3, asphere |
| 7 | -21.254 | 0.755 | air | asphere |
| 8 | 22.719 | 0.674 | 1.64 / 23.3 | element 4, asphere |
| 9 | 8.619 | 0.142 | air | asphere |
| 10 | 2.619 | 1 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.972 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.418 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.17825 | -8.3116E-03 | 5.5574E-03 | 3.1122E-03 | -1.5075E-02 | 1.13E-02 | -3.0976E-03 | 0 |
| 3 | -85.001 | -1.5026E-01 | 3.361E-01 | -4.0317E-01 | 2.8168E-01 | -1.0684E-01 | 1.644E-02 | 0 |
| 4 | -61.179 | -2.0838E-01 | 5.0437E-01 | -6.3101E-01 | 4.7625E-01 | -1.9446E-01 | 3.2979E-02 | 0 |
| 5 | -23.589 | 3.3906E-03 | 1.3833E-01 | -1.9318E-01 | 1.9178E-01 | -1.0669E-01 | 2.8746E-02 | 0 |
| 6 | -1.0011 | -5.9126E-02 | -5.3748E-02 | 1.0206E-01 | -9.8054E-02 | 4.3631E-02 | -4.4546E-03 | 0 |
| 7 | -44.562 | -5.9451E-02 | 1.7446E-02 | -7.8978E-02 | 1.2259E-01 | -9.1665E-02 | 3.4472E-02 | -4.8569E-03 |
| 8 | -90 | 4.3324E-02 | -8.205E-02 | 5.4507E-02 | -2.4008E-02 | 5.0433E-03 | -3.7451E-04 | 0 |
| 9 | -9.6068 | -3.3241E-02 | 5.4628E-03 | -5.1298E-04 | -9.4162E-04 | 2.8417E-04 | -2.2377E-05 | 0 |
| 10 | -1.5074 | -1.7609E-01 | 5.8841E-02 | -1.299E-02 | 2.1218E-03 | -2.3089E-04 | 1.4341E-05 | -3.8063E-07 |
| 11 | -1.1856 | -1.1436E-01 | 3.7276E-02 | -9.8546E-03 | 1.7534E-03 | -1.8742E-04 | 1.0723E-05 | -2.503E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.01 | mm | 0.02 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.7 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.5 | mm | 0.06 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 24.45 | mm | 0.196 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -22.12 | mm | 0.177 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -32.34 | mm | 0.259 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
