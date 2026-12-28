# Wide-angle lens, 4 elements, 2.2 mm, f/2.5

- lens: US8908291B1/embodiment-2
- source: US8908291B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.2
- f_number: 2.5
- half_field_deg: 45.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Glory Science Co., Ltd. from the patent "Optical lens system". It has 4
elements and 8 aspheric surfaces. The focal length is 2.2 mm at f/2.5, with a half field of 45.9
degrees.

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
- Half field: 45.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.04 | air | stop |
| 2 | 1.82 | 0.46 | 1.544 / 56 | element 1, asphere |
| 3 | -5.71 | 0.2 | air | asphere |
| 4 | -14.68 | 0.25 | 1.642 / 22 | element 2, asphere |
| 5 | 3.44 | 0.19 | air | asphere |
| 6 | -2.56 | 0.62 | 1.544 / 56 | element 3, asphere |
| 7 | -0.62 | 0.14 | air | asphere |
| 8 | 1.03 | 0.25 | 1.544 / 56 | element 4, asphere |
| 9 | 0.45 | 0.39 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64 |  |
| 11 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -18.5989 | 2.501E-01 | -1.3873E+00 | 2.139E+00 | 5.771E+00 | -7.46549E+01 | 1.607376E+02 |
| 3 | 69.62838 | -5.407E-01 | 1.642E-01 | -1.2215E+00 | 4.835E-01 | 1.26344E+01 | -1.67486E+01 |
| 4 | 94.17092 | -9.99E-01 | 1.1533E+00 | -7.348E+00 | 3.27357E+01 | -4.2812E+01 | 1.34077E+01 |
| 5 | -100 | -2.466E-01 | 3.45E-02 | 7.284E-01 | -1.3466E+00 | 2.3236E+00 | -1.5321E+00 |
| 6 | 0.4093 | 4.5E-03 | 3.576E-01 | -4.797E-01 | -6.88E-02 | 3.859E-01 | -1.639E-01 |
| 7 | -1.857 | 8.23E-02 | -3.626E-01 | 3.08E-01 | 5.311E-01 | -6.83E-01 | 2.257E-01 |
| 8 | -18.881 | -1.255E-01 | -1.81E-02 | 4.27E-02 | -8.1E-03 | -1.3E-03 | 3E-04 |
| 9 | -4.0749 | -1.772E-01 | 1.039E-01 | -4.69E-02 | 1.08E-02 | -7E-04 | -1E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.34 | mm | 0.0107 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.73 | mm | 0.0138 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated 1.35174): rounding of radius -0.62 explains 1.352
  against printed 1.34.
