# Miniature camera lens, 5 elements, 3.74 mm, f/2.06

- lens: US9348117B1/embodiment-1
- source: US9348117B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.74
- f_number: 2.06
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 3.74 mm at f/2.06, with a half field of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.317 | air | stop |
| 2 | 1.441 | 0.677 | 1.544 / 55.9 | element 1, asphere |
| 3 | 14.495 | 0.037 | air | asphere |
| 4 | 7.53 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.33 | 0.385 | air | asphere |
| 6 | 10.837 | 0.27 | 1.639 / 23.5 | element 3, asphere |
| 7 | 9.073 | 0.251 | air | asphere |
| 8 | -4.374 | 0.753 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.036 | 0.393 | air | asphere |
| 10 | -6.757 | 0.309 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.446 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.455 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.394 | 1.8141E-01 | -9.3665E-02 | 1.6431E-01 | -3.5183E-01 | 4.619E-01 | -2.4315E-01 | 0 |
| 3 | -14.812 | -2.8851E-01 | 8.971E-01 | -1.1693E+00 | 3.3751E-01 | 3.0442E-01 | -2.15E-01 | 0 |
| 4 | -48.583 | -3.5954E-01 | 1.2212E+00 | -1.7771E+00 | 1.0608E+00 | -2.4494E-01 | 0 | 0 |
| 5 | -17.428 | 4.1942E-02 | 2.5207E-01 | -1.7041E-01 | -1.3611E-01 | 2.1872E-01 | 0 | 0 |
| 6 | -3.3227 | -2.9512E-01 | 1.9462E-01 | -3.6206E-01 | 4.5648E-01 | -1.77E-01 | 8.0172E-03 | 0 |
| 7 | -43.086 | -2.3886E-01 | 1.8504E-01 | -2.3038E-01 | 2.1156E-01 | -6.8044E-02 | 5.5731E-03 | 0 |
| 8 | -2.0953 | -5.4352E-02 | 1.0867E-01 | -3.7278E-02 | -2.6711E-03 | 3.0561E-03 | -3.9999E-04 | 0 |
| 9 | -2.5465 | -2.5219E-02 | -1.8432E-02 | 7.0124E-02 | -1.9049E-02 | -8.8239E-03 | 4.6844E-03 | -5.8551E-04 |
| 10 | 0.93168 | -1.6629E-01 | 1.596E-01 | -1.0975E-01 | 4.8048E-02 | -1.1787E-02 | 1.4916E-03 | -7.6309E-05 |
| 11 | -9.8572 | -1.1859E-01 | 7.5663E-02 | -3.8492E-02 | 1.233E-02 | -2.3884E-03 | 2.5424E-04 | -1.1222E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.74 | mm | 0.015 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.89 | mm | 0.0231 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.38 | mm | 0.043 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -92.76 | mm | 0.742 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.31 | mm | 0.0185 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.16 | mm | 0.0173 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A16 of surfaces 7, 9, 10 are
  placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
