# Miniature camera lens, 3 elements, 4.24 mm, f/2.85

- lens: US8570667B2/table-4
- source: US8570667B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.24
- f_number: 2.85
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
capture". It has 3 elements and 6 aspheric surfaces. The focal length is 4.24 mm at f/2.85, with a
half field of 37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.276 | air | stop |
| 2 | -8.546 | 1.066 | 1.53 / 55.8 | element 1, asphere |
| 3 | -1.40531 | 0.948 | air | asphere |
| 4 | -0.50652 | 0.359 | 1.634 / 23.8 | element 2, asphere |
| 5 | -1.0204 | 0.101 | air | asphere |
| 6 | 1.75425 | 1.154 | 1.53 / 55.8 | element 3, asphere |
| 7 | -15.2875 | 1.3 | air | asphere |
| 8 | infinity | 0.4 | 1.517 / 64.2 |  |
| 9 | infinity | 1.429 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1 | -7.66142E-02 | -1.00968E-01 | 1.79669E-01 | -3.18507E-01 | -1.20045E-01 | 3.54767E-01 | 0 |
| 3 | -0.378698 | -2.38672E-02 | -3.16739E-02 | 1.66252E-02 | 1.71306E-02 | -2.77641E-02 | -1.26604E-03 | 7.37143E-03 |
| 4 | -1.78938 | -2.81569E-02 | 4.83917E-02 | 1.06675E-02 | -7.68467E-03 | 6.21862E-04 | 7.49865E-05 | 0 |
| 5 | -2.78425 | -1.30532E-02 | 1.945E-02 | -3.26108E-03 | 1.7284E-04 | 3.33097E-04 | -5.73773E-05 | 0 |
| 6 | -11.6625 | 1.56492E-02 | -1.436E-03 | -5.91796E-04 | 2.95659E-05 | 1.13128E-05 | -9.69373E-07 | 0 |
| 7 | -1 | 4.12032E-02 | -4.16126E-03 | -2.40254E-04 | -1.01094E-04 | 3.94304E-05 | -3.02487E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.24 | mm | 0.017 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.02 | mm | 0.0242 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.18 | mm | 0.0174 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.04 | mm | 0.0243 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
