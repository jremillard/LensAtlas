# Camera lens, 5 elements, 11 mm, f/2.7

- lens: US10698177B2/table-5
- source: US10698177B2
- example: Table 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11
- f_number: 2.7
- half_field_deg: 13
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It has 5
elements and 10 aspheric surfaces. The focal length is 11 mm at f/2.7.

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
- Half field: 13 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.894 | air | stop |
| 2 | 2.395 | 1.13 | 1.544 / 55.95 | element 1, asphere |
| 3 | 5.427 | 0.05 | air | asphere |
| 4 | 4.083 | 0.659 | 1.544 / 55.95 | element 2, asphere |
| 5 | 84.737 | 0.049 | air | asphere |
| 6 | -13.241 | 0.249 | 1.636 / 23.97 | element 3, asphere |
| 7 | 5.95 | 1.761 | air | asphere |
| 8 | -5.065 | 0.271 | 1.544 / 55.95 | element 4, asphere |
| 9 | 13.642 | 1.13 | air | asphere |
| 10 | 20.627 | 0.613 | 1.636 / 23.97 | element 5, asphere |
| 11 | 281.873 | 0.1 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.17 |  |
| 13 | infinity | 2.782 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.187 | -6.61E-03 | 2.46E-03 | -6.29E-04 | 0 | 0 | 0 |
| 3 | 0 | -6.25E-03 | -5.8E-03 | 1.01E-03 | 0 | 0 | 0 |
| 4 | 0.927 | 7.86E-03 | -1.11E-02 | 7.96E-04 | 0 | 0 | 0 |
| 5 | 0 | -4.42E-03 | -4.58E-03 | 3.61E-04 | 0 | 0 | 0 |
| 6 | 0 | 2.54E-02 | -1.58E-03 | -1.92E-03 | 6.51E-04 | 0 | 0 |
| 7 | 12.3 | 3.3E-02 | 2.14E-02 | -1.64E-02 | 3.88E-03 | 0 | 0 |
| 8 | 0 | 4.27E-02 | -3.95E-02 | 9.15E-03 | -1.26E-03 | -5.58E-04 | 0 |
| 9 | 0 | 5.42E-02 | -2.58E-02 | 6.99E-03 | -1.94E-03 | 2.32E-04 | 0 |
| 10 | 0 | -1.78E-02 | 6.69E-03 | 1.03E-05 | -2.28E-04 | 4.38E-05 | -3.89E-06 |
| 11 | 0 | -2.45E-02 | 7.17E-03 | -1.73E-03 | 4.24E-04 | -4.12E-05 | 1.17E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
