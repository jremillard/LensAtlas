# Miniature camera lens, 4 elements, 2.1 mm, f/2.08

- lens: US8508863B2/embodiment-4
- source: US8508863B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- f_number: 2.08
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens system". It has 4
elements and 8 aspheric surfaces. The focal length is 2.1 mm at f/2.08, with a half field of 37.5
degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.17177 | 0.447 | 1.566 / 61.1 | element 1, asphere |
| 2 | -4.2252 | -0.035 | air | asphere |
| 3 | infinity | 0.396 | air | stop |
| 4 | -4.0294 | 0.243 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.8678 | 0.126 | air | asphere |
| 6 | -1.8554 | 0.568 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.58818 | 0.03 | air | asphere |
| 8 | 0.86321 | 0.3 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.46845 | 0.6 | air | asphere |
| 10 | infinity | 0.21 | 1.516 / 64.1 |  |
| 11 | infinity | 0.379 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.57005 | -1.01332E-01 | -3.91465E-01 | 4.52825E-01 | -1.57154E+00 | 0 | 0 | 0 |
| 2 | -60.0293 | -4.42145E-01 | 1.28401E-01 | -1.14462E+00 | 1.94223E+00 | 0 | 0 | 0 |
| 4 | 1 | -9.1391E-01 | 2.36973E-01 | 5.16425E-01 | -4.32059E-01 | 3.47461E+00 | 0 | 0 |
| 5 | -90 | -3.05534E-01 | -1.09835E-01 | 1.75254E-01 | 0 | 0 | 0 | 0 |
| 6 | 4.14981 | 7.76091E-01 | -3.85483E+00 | 1.87193E+01 | -6.38267E+01 | 1.34058E+02 | -1.48699E+02 | 6.77412E+01 |
| 7 | -3.98639 | -8.355E-01 | 1.72886E+00 | -2.1343E+00 | -4.14673E-01 | 4.65982E+00 | -2.78454E+00 | -3.43171E-01 |
| 8 | -6.07692 | -1.5146E-01 | 1.25576E-01 | -1.30397E-01 | 1.3706E-01 | -8.3861E-02 | 2.49865E-02 | -2.82208E-03 |
| 9 | -3.89148 | -1.99803E-01 | 1.84935E-01 | -1.48683E-01 | 7.62721E-02 | -1.90963E-02 | 3.84199E-04 | 4.4589E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.6 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.05 | mm | 0.0244 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.37 | mm | 0.011 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.57 | mm | 0.0206 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
