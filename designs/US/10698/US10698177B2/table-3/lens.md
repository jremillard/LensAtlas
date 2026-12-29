# Miniature camera lens, 5 elements, 8 mm, f/2.72

- lens: US10698177B2/table-3
- source: US10698177B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8
- f_number: 2.72
- half_field_deg: 13
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 8 mm at f/2.72.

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
| 1 | infinity | -0.737 | air | stop |
| 2 | 1.74 | 0.991 | 1.515 / 56.96 | element 1, asphere |
| 3 | 5.144 | 0.036 | air | asphere |
| 4 | 3.477 | 0.455 | 1.515 / 56.96 | element 2, asphere |
| 5 | -37.963 | 0.036 | air | asphere |
| 6 | -14.751 | 0.19 | 1.64 / 23.53 | element 3, asphere |
| 7 | 3.425 | 1.43 | air | asphere |
| 8 | -2.106 | 0.249 | 1.544 / 55.95 | element 4, asphere |
| 9 | -14.656 | 0.481 | air | asphere |
| 10 | 12.711 | 0.46 | 1.64 / 23.53 | element 5, asphere |
| 11 | -123.097 | 0.036 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.17 |  |
| 13 | infinity | 2.06 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.0136 | -5.31E-03 | -4.72E-04 | -5.7E-04 | 0 | 0 | 0 |
| 3 | 0 | 7.34E-03 | -2.51E-02 | 1.04E-02 | 0 | 0 | 0 |
| 4 | 1.59 | 1.9E-02 | -4.4E-02 | 6.55E-03 | 0 | 0 | 0 |
| 5 | 0 | -3.54E-03 | -2.7E-02 | 6.72E-03 | 0 | 0 | 0 |
| 6 | 0 | 4.87E-02 | -1.89E-02 | -7.88E-03 | 7.59E-03 | 0 | 0 |
| 7 | 8.31 | 7.59E-02 | -2.51E-03 | -3.27E-02 | 1.04E-02 | 0 | 0 |
| 8 | 0 | 2.26E-01 | -2.94E-01 | 1.28E-01 | -9.04E-02 | 2.69E-02 | 0 |
| 9 | 0 | 2.54E-01 | -1.48E-01 | -4.44E-02 | 5.7E-02 | -1.36E-02 | 0 |
| 10 | 0 | -3.63E-02 | 6.27E-02 | -1.15E-02 | -9.17E-03 | 5.08E-03 | -8.09E-04 |
| 11 | 0 | -6.99E-02 | 5.26E-02 | -2.59E-02 | 1.69E-02 | -5.66E-03 | 6.17E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number.
- Field: the plots of the patent are labelled up to this angle.
