# Miniature camera lens, 4 elements, 2.2 mm, f/2.6

- lens: US8411377B2/table-19
- source: US8411377B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.2
- f_number: 2.6
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
photographing". It has 4 elements and 8 aspheric surfaces. The focal length is 2.2 mm at f/2.6, with
a half field of 37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.55569 | 0.329 | 1.544 / 55.9 | element 1, asphere |
| 2 | -2.11337 | -0.041 | air | asphere |
| 3 | infinity | 0.445 | air | stop |
| 4 | -1.02655 | 0.293 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.98063 | 0.1 | air | asphere |
| 6 | -1.35529 | 0.392 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.27213 | 0.04 | air | asphere |
| 8 | 1.92172 | 0.651 | 1.634 / 23.8 | element 4, asphere |
| 9 | 1.02868 | 0.4 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.313 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -50 | 2.64285E-02 | -1.53304E+00 | 1.77197E+00 | -9.82509E+00 | 3.02281E+01 | -5.47439E+01 |
| 2 | 4.48476 | -3.67548E-01 | 1.28552E+00 | -1.66155E+01 | 6.99811E+01 | -9.51422E+01 | -5.07121E+01 |
| 4 | -1 | -4.15842E-01 | 2.91656E+00 | 6.99294E-01 | -7.56293E+01 | 2.91917E+02 | -3.34071E+02 |
| 5 | 0.846549 | 9.1964E-01 | -9.18498E-01 | 4.98548E-01 | 5.23165E-01 | -1.10786E+01 | 2.76037E+01 |
| 6 | -37.9381 | 5.23072E-01 | 2.08744E+00 | -1.8536E+01 | 5.21574E+01 | -7.26997E+01 | 3.91002E+01 |
| 7 | -28.4296 | -3.89676E-01 | 1.92783E+00 | -4.30613E+00 | 3.61794E+00 | -1.76083E+00 | 1.24751E-01 |
| 8 | 1.65013 | -6.16015E-01 | -2.93905E-01 | 9.09998E-01 | -8.19278E-01 | -1.43524E+00 | 6.64409E-01 |
| 9 | -5.90907 | -2.63883E-01 | 1.71047E-01 | -1.21653E-01 | 5.01993E-02 | -1.66989E-02 | 3.76175E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.2 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.18 | mm | 0.0174 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.4 | mm | 0.0992 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.32 | mm | 0.115 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.87 | mm | 0.039 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
