# Miniature camera lens, 5 elements, 3.75 mm, f/2.4

- lens: USRE47270E/example-1
- source: USRE47270E
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.75
- f_number: 2.4
- half_field_deg: 34.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.75 mm at f/2.4, with a half field of 34.2 degrees.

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
- Half field: 34.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.494 | 0.554 | 1.5346 / 56 | element 1, stop, asphere |
| 2 | 15.307 | 0.055 | air | asphere |
| 3 | 4.867 | 0.295 | 1.6354 / 23.9 | element 2, asphere |
| 4 | 2.081 | 0.395 | air | asphere |
| 5 | 199.951 | 0.443 | 1.5346 / 56 | element 3, asphere |
| 6 | -13.687 | 0.479 | air | asphere |
| 7 | -5.445 | 0.352 | 1.5346 / 56 | element 4, asphere |
| 8 | -5.735 | 0.05 | air | asphere |
| 9 | 1.429 | 0.69 | 1.5346 / 56 | element 5, asphere |
| 10 | 1.179 | 0.23 | air | asphere |
| 11 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 12 | infinity | 0.671 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.232E-03 | -4.156E-02 | 1.146E-01 | -1.02E-01 | 0 | 0 | 0 |
| 2 | 0 | -2.852E-01 | 7.759E-01 | -9.391E-01 | 3.755E-01 | 0 | 0 | 0 |
| 3 | 0 | -3.709E-01 | 1.044E+00 | -1.322E+00 | 6.076E-01 | 0 | 0 | 0 |
| 4 | 0 | -1.733E-01 | 5.688E-01 | -7.018E-01 | 3.827E-01 | 0 | 0 | 0 |
| 5 | 0 | -2.063E-01 | 1.702E-01 | -1.919E-01 | 1.962E-01 | -3.889E-02 | -7.757E-02 | 7.712E-02 |
| 6 | 0 | -1.502E-01 | 7.633E-02 | -2.745E-01 | 4.997E-01 | -4.127E-01 | 1.599E-01 | -1.374E-02 |
| 7 | 0 | 3.64E-01 | -4.621E-01 | 3.053E-01 | -1.135E-01 | -4.504E-03 | 1.468E-02 | -2.511E-03 |
| 8 | 0 | 7.839E-02 | 3.33E-02 | -7.131E-02 | 3.114E-02 | -7.637E-03 | 1.613E-03 | -2.096E-04 |
| 9 | -1.189 | -4.505E-01 | 2.283E-01 | -5.421E-02 | 2.224E-03 | 1.448E-03 | -1.66E-04 | -1.344E-05 |
| 10 | -2.993 | -2.108E-01 | 1.146E-01 | -4.59E-02 | 1.134E-02 | -1.666E-03 | 1.401E-04 | -6.057E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.75 | mm | 0.015 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
