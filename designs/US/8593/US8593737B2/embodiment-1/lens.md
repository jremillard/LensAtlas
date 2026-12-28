# Miniature camera lens, 5 elements, 6.03 mm, f/2.85

- lens: US8593737B2/embodiment-1
- source: US8593737B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.03
- f_number: 2.85
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 6.03 mm at f/2.85, with a
half field of 33 degrees.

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
- Half field: 33.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.61758 | 0.724 | 1.64 / 23.3 | element 1, asphere |
| 2 | 1.99308 | 0.422 | air | asphere |
| 3 | infinity | 0.275 | air | stop |
| 4 | 14.759 | 1.053 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.98184 | 1.243 | air | asphere |
| 6 | -2.91978 | 0.944 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.12483 | 0.424 | air | asphere |
| 8 | -0.83961 | 0.834 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.83484 | 0.05 | air | asphere |
| 10 | 2.41186 | 1.928 | 1.544 / 55.9 | element 5, asphere |
| 11 | 100 | 1.5 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 |  |
| 13 | infinity | 1.605 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.161285 | -2.61088E-03 | -1.83808E-03 | 9.32589E-04 | -1.04847E-04 | 0 | 0 |
| 2 | 1.66424 | -1.9408E-02 | -2.63893E-02 | 2.20631E-02 | -1.44201E-02 | 0 | 0 |
| 4 | 1 | -1.21692E-02 | -6.68325E-03 | 6.07931E-03 | 2.05031E-03 | -5.56801E-04 | 0 |
| 5 | 0.530031 | -1.70007E-02 | -3.4682E-03 | 1.40178E-03 | 7.26463E-04 | -1.03741E-03 | 4.82007E-04 |
| 6 | 1 | -1.1812E-02 | 5.78436E-04 | 1.46097E-04 | 3.01165E-04 | 0 | 0 |
| 7 | -0.12968 | -6.51458E-03 | -1.11677E-03 | 3.46096E-04 | 3.58696E-05 | 0 | 0 |
| 8 | -1.94038 | -4.17311E-02 | 1.0277E-02 | -8.0314E-04 | 0 | 0 | 0 |
| 9 | -1.03124 | 1.29493E-02 | -1.09269E-03 | 2.04488E-04 | 5.883E-06 | -4.18823E-06 | 2.90076E-07 |
| 10 | -7.99668 | -1.44825E-03 | 2.84688E-04 | -1.70285E-04 | 1.93972E-05 | -9.73145E-07 | 0 |
| 11 | 1 | -2.4241E-04 | -2.9797E-04 | -4.50988E-05 | 5.78107E-06 | -2.45328E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.03 | mm | 0.0241 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -23.84 | mm | 0.191 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.66 | mm | 0.0373 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.11 | mm | 0.0809 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.59 | mm | 0.0287 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.51 | mm | 0.0361 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
