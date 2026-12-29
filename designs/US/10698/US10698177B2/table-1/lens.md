# Camera lens, 5 elements, 11 mm, f/2.75

- lens: US10698177B2/table-1
- source: US10698177B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11
- f_number: 2.75
- half_field_deg: 13
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It has 5
elements and 10 aspheric surfaces. The focal length is 11 mm at f/2.75.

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
| 1 | infinity | -1.013 | air | stop |
| 2 | 2.391 | 1.361 | 1.515 / 56.96 | element 1, asphere |
| 3 | 7.069 | 0.05 | air | asphere |
| 4 | 4.779 | 0.625 | 1.515 / 56.96 | element 2, asphere |
| 5 | -52.173 | 0.05 | air | asphere |
| 6 | -20.272 | 0.262 | 1.64 / 23.53 | element 3, asphere |
| 7 | 4.707 | 1.966 | air | asphere |
| 8 | -2.894 | 0.342 | 1.544 / 55.95 | element 4, asphere |
| 9 | -20.141 | 0.661 | air | asphere |
| 10 | 17.468 | 0.633 | 1.64 / 23.53 | element 5, asphere |
| 11 | -169.172 | 0.05 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.17 |  |
| 13 | infinity | 2.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.0136 | -2.05E-03 | -9.63E-05 | -6.15E-05 | 0 | 0 | 0 |
| 3 | 0 | 2.83E-03 | -5.11E-03 | 1.12E-03 | 0 | 0 | 0 |
| 4 | 1.59 | 7.31E-03 | -8.97E-03 | 7.07E-04 | 0 | 0 | 0 |
| 5 | 0 | -1.36E-03 | -5.51E-03 | 7.25E-04 | 0 | 0 | 0 |
| 6 | 0 | 1.88E-02 | -3.86E-03 | -8.51E-04 | 4.34E-04 | 0 | 0 |
| 7 | 8.31 | 2.93E-02 | -5.13E-04 | -3.53E-03 | 5.93E-04 | 0 | 0 |
| 8 | 0 | 8.69E-02 | -5.99E-02 | 1.38E-02 | -5.17E-03 | 8.14E-04 | 0 |
| 9 | 0 | 9.79E-02 | -3.02E-02 | -4.79E-03 | 3.26E-03 | -4.13E-04 | 0 |
| 10 | 0 | -1.4E-02 | 1.28E-02 | -1.24E-03 | -5.24E-04 | 1.54E-04 | -1.3E-05 |
| 11 | 0 | -2.69E-02 | 1.07E-02 | -2.79E-03 | 9.67E-04 | -1.71E-04 | 9.89E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number.
- Field: the plots of the patent are labelled up to this angle.
