# Miniature camera lens, 5 elements, 5 mm, f/2.45

- lens: US8345358B2/embodiment-4
- source: US8345358B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- f_number: 2.45
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largen Precision Co., Ltd. from the patent "Image-capturing optical lens
assembly". It has 5 elements and 8 aspheric surfaces. The focal length is 5 mm at f/2.45, with a
half field of 38.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.94127 | 0.5 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.3714 | 2.976 | air | asphere |
| 3 | 5.7307 | 0.502 | 1.544 / 55.9 | element 2, asphere |
| 4 | 23.8095 | 0.05 | air | asphere |
| 5 | infinity | 0.109 | air | stop |
| 6 | 5.079 | 2.073 | 1.62 / 60.3 | element 3 |
| 7 | -5.079 | 0.55 | air |  |
| 8 | 20 | 0.6 | 1.65 / 21.4 | element 4, asphere |
| 9 | 3.1917 | 0.347 | air | asphere |
| 10 | -38.4615 | 0.583 | 1.544 / 55.9 | element 5, asphere |
| 11 | -4.5299 | 3 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 |  |
| 13 | infinity | 2.151 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.71822 | 1.50564E-03 | 1.46424E-04 | -5.95934E-05 | 3.02944E-06 | 0 | 0 |
| 2 | -1.55203 | 2.65024E-02 | 2.29291E-03 | 1.35079E-04 | 3.55351E-05 | 0 | 0 |
| 3 | -0.672801 | -4.66217E-03 | 2.53702E-03 | -9.49677E-04 | 1.66026E-04 | 0 | 0 |
| 4 | -85.0842 | -8.89413E-03 | 2.3235E-03 | -8.85654E-04 | 1.72681E-04 | 0 | 0 |
| 8 | -87.2604 | -4.82135E-02 | 6.84826E-03 | -9.04923E-04 | 8.56167E-05 | 2.41286E-05 | -4.28322E-06 |
| 9 | -10.3828 | -1.89238E-02 | 1.48434E-03 | 7.48503E-04 | -5.45223E-05 | 0 | 0 |
| 10 | 1 | -8.82586E-03 | 4.69088E-03 | 4.87148E-04 | -1.35961E-04 | 0 | 0 |
| 11 | -18.8095 | -1.94206E-02 | 9.14502E-03 | -3.55597E-04 | -8.16617E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.32 | mm | 0.0426 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 13.74 | mm | 0.11 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.44 | mm | 0.0355 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.93 | mm | 0.0474 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.38 | mm | 0.075 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
