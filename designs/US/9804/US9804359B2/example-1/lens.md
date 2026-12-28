# Miniature camera lens, 6 elements, 5.39 mm, f/2.8

- lens: US9804359B2/example-1
- source: US9804359B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.39
- f_number: 2.8
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 5.39 mm at f/2.8, with a half field of 35.9 degrees.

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
- Half field: 35.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.803 | 0.599 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | 75.088 | 0.044 | air | asphere |
| 3 | 17.983 | 0.24 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 2.763 | 0.392 | air | asphere |
| 5 | 2.835 | 0.294 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 2.499 | 0.079 | air | asphere |
| 7 | 10.641 | 1.266 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -7.103 | 0.586 | air | asphere |
| 9 | 9.085 | 0.915 | 1.6355 / 23.9 | element 5, asphere |
| 10 | -20.46 | 0.326 | air | asphere |
| 11 | -3.909 | 0.327 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 4.363 | 0.14 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.824 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.577E-03 | 1.491E-02 | -2.507E-02 | 1.004E-02 | 7.42E-03 | -5.583E-03 | -5.237E-04 |
| 2 | 0 | 1.968E-01 | -4.838E-01 | 5.798E-01 | -3.688E-01 | 1.006E-01 | 3.327E-03 | -5.583E-03 |
| 3 | 0 | 2.062E-01 | -5.05E-01 | 6.018E-01 | -3.339E-01 | 4.381E-02 | 3.039E-02 | -8.025E-03 |
| 4 | 0 | 4.758E-02 | -1.038E-01 | 1.479E-01 | -6.283E-02 | -5.044E-03 | 4.647E-03 | 3.424E-03 |
| 5 | 0 | -1.081E-01 | -5.34E-02 | 6.032E-02 | -5.856E-02 | 5.469E-02 | -4.127E-02 | 1.202E-02 |
| 6 | 0 | -9.592E-02 | -2.052E-02 | -1.48E-03 | 1.644E-02 | -1.316E-02 | 1.724E-03 | 1.396E-03 |
| 7 | 0 | -5.592E-04 | 2.119E-02 | -2.618E-02 | 9.699E-03 | -2.323E-04 | 3.632E-04 | -2.301E-04 |
| 8 | 0 | -4.649E-02 | 3.08E-02 | -1.554E-02 | 6.892E-03 | -4.493E-04 | -6.392E-04 | 1.364E-04 |
| 9 | 0 | -7.032E-02 | 8.799E-03 | -8.14E-03 | 9.721E-04 | 1.048E-03 | -4.594E-04 | 6.309E-05 |
| 10 | 0 | 2.83E-03 | -1.212E-02 | 1.612E-03 | 2.672E-05 | 9.905E-07 | 1.981E-08 | -1.506E-07 |
| 11 | 0 | -6.701E-03 | 1.791E-03 | 4.443E-05 | 5.991E-06 | -3.271E-06 | 1.764E-07 | 3.35E-09 |
| 12 | 0 | -5.308E-02 | 1.114E-02 | -1.312E-03 | 6.144E-05 | -2.698E-07 | 2.622E-08 | -7.225E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.39 | mm | 0.0216 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.446 | mm | 0.0276 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.17 | mm | 0.0414 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -56.589 | mm | 0.453 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.171 | mm | 0.0654 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10.02 | mm | 0.0802 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.805 | mm | 0.0304 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
