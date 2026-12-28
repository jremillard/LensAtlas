# Miniature camera lens, 4 elements, 7.31 mm, f/2.8

- lens: US9753254B2/embodiment-8
- source: US9753254B2
- example: Embodiment 8, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.31
- f_number: 2.8
- half_field_deg: 16
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing device, and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 7.31 mm at f/2.8, with a half field of 16 degrees.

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
- Half field: 16.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5 | air | stop |
| 2 | 1.895 | 1.1 | 1.535 / 55.7 | element 1, asphere |
| 3 | -10.413 | 0.475 | air | asphere |
| 4 | -1.996 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | -85.758 | 1.91 | air | asphere |
| 6 | 16.87 | 0.645 | 1.639 / 23.5 | element 3, asphere |
| 7 | -4.565 | 0.088 | air | asphere |
| 8 | 4.963 | 0.318 | 1.535 / 55.7 | element 4, asphere |
| 9 | 1.812 | 0.7 | air | asphere |
| 10 | infinity | 0.5 | 1.517 / 64.2 |  |
| 11 | infinity | 1.018 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.5355 | 2.6744E-02 | 3.1043E-03 | -6.4874E-04 | 6.699E-04 | -2.2534E-05 | 0 |
| 3 | -3.4244 | 1.8138E-02 | 7.2859E-04 | -2.4706E-03 | 1.0979E-03 | -1.7847E-04 | 0 |
| 4 | 0.039397 | 3.4935E-01 | -3.5869E-01 | 2.7922E-01 | -1.3077E-01 | 2.6017E-02 | 0 |
| 5 | 90 | 3.3028E-01 | -2.8335E-01 | 1.8955E-01 | -4.7592E-02 | -1.5281E-02 | 1.0122E-02 |
| 6 | 45.847 | 2.9383E-02 | -2.5609E-02 | 1.0324E-02 | -5.9882E-03 | 1.4909E-03 | -1.7228E-04 |
| 7 | -58.288 | -7.3131E-03 | -3.6647E-03 | -6.659E-03 | 3.0222E-03 | -4.7542E-04 | 6.9226E-06 |
| 8 | -79.846 | -1.2576E-01 | 3.1763E-02 | 5.3728E-03 | -2.363E-03 | 2.3569E-04 | -6.0119E-06 |
| 9 | -11.146 | -8.4191E-02 | 3.2044E-02 | 2.9447E-04 | -1.842E-03 | 2.7302E-04 | 3.9778E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.31 | mm | 0.0292 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.09 | mm | 0.0247 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.2 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.69 | mm | 0.0455 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.53 | mm | 0.0442 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
