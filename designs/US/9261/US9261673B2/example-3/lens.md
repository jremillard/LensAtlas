# Miniature camera lens, 7 elements, 9.16 mm, f/2.2

- lens: US9261673B2/example-3
- source: US9261673B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.16
- f_number: 2.2
- half_field_deg: 33.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 9.16 mm at f/2.2, with a half field of 33.6 degrees.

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
- Half field: 33.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.686 | 1.56 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 44.083 | -0.003 | air | asphere |
| 3 | infinity | 0.105 | air | stop |
| 4 | 9.892 | 0.859 | 1.6355 / 24 | element 2, asphere |
| 5 | 5.248 | 0.157 | air | asphere |
| 6 | 9.581 | 0.717 | 1.5346 / 56.1 | element 3, asphere |
| 7 | -35.654 | 0.786 | air | asphere |
| 8 | -4.605 | 0.788 | 1.5346 / 56.1 | element 4, asphere |
| 9 | -4.271 | 0.03 | air | asphere |
| 10 | -12.412 | 1.699 | 1.6355 / 24 | element 5, asphere |
| 11 | -10.957 | 0.942 | air | asphere |
| 12 | 9.961 | 0.965 | 1.6355 / 24 | element 6, asphere |
| 13 | 5.142 | 0.623 | air | asphere |
| 14 | 5.891 | 1.292 | 1.5346 / 56.1 | element 7, asphere |
| 15 | 3.732 | 0.7 | air | asphere |
| 16 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.228E-04 | 5.257E-05 | -7.167E-05 | 6.642E-06 | -2.064E-07 | -1.718E-08 | -3.672E-09 |
| 2 | 0 | 1.706E-02 | -1.665E-02 | 5.716E-03 | -9.533E-04 | 4.016E-05 | 9.227E-06 | -1.01E-06 |
| 4 | 0 | 1.824E-02 | -2.073E-02 | 7.501E-03 | -1.362E-03 | 8.09E-05 | 1.019E-05 | -1.349E-06 |
| 5 | 0 | 1.418E-02 | -1.191E-02 | 2.763E-03 | -3.305E-04 | 9.678E-06 | 1.516E-06 | -3.088E-08 |
| 6 | 0 | 1.439E-02 | -7.365E-03 | 1.463E-03 | -1.649E-04 | 9.715E-06 | 3.826E-07 | -5.052E-08 |
| 7 | 0 | -4.115E-03 | -4.089E-04 | 2.326E-04 | -1.364E-05 | -4.022E-07 | -3.544E-07 | 2.426E-10 |
| 8 | 0 | -8.156E-03 | 7.335E-04 | 1.82E-04 | -3.874E-05 | 9.548E-08 | 2.413E-07 | 3.202E-08 |
| 9 | 0 | -3.284E-03 | 1.711E-04 | -3.665E-05 | -1.211E-06 | -1.67E-06 | 1.315E-07 | 3.488E-08 |
| 10 | 0 | -3.774E-03 | -1.071E-03 | -1.09E-04 | -1.136E-06 | -1.366E-06 | -6.579E-08 | -7.522E-09 |
| 11 | 0 | -1.977E-03 | -3.375E-04 | 5.84E-06 | -9.285E-07 | 9.105E-08 | 7.992E-09 | 1.009E-11 |
| 12 | 0 | -5.918E-03 | -1.97E-05 | 2.285E-06 | 2.484E-07 | 6.113E-09 | 6.331E-10 | -6.092E-11 |
| 13 | 0 | -7.396E-03 | 8.056E-05 | 2.029E-06 | -9.873E-08 | 3.717E-09 | -5.325E-11 | -5.178E-12 |
| 14 | 0 | -1.274E-02 | 4.084E-04 | -7.883E-07 | 4.755E-08 | -4.159E-09 | -4.673E-10 | 1.49E-11 |
| 15 | -4.383 | -5.567E-03 | 2.4E-04 | -9.162E-06 | 1.827E-07 | 9.388E-09 | -5.768E-10 | 8.323E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.16 | mm | 0.0366 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
