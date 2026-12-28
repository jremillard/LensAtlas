# Miniature camera lens, 6 elements, 4.75 mm, f/2.1

- lens: US9835825B2/example-2
- source: US9835825B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.75
- f_number: 2.1
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.75 mm at f/2.1, with a half field of 39.3 degrees.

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
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.897 | 0.79 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | 18.874 | 0.033 | air | asphere |
| 3 | -103.833 | 0.239 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 3.587 | 0.187 | air | asphere |
| 5 | 2.985 | 0.534 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 13.86 | 0.4 | air | asphere |
| 7 | -3.124 | 0.467 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -3.404 | 0.341 | air | asphere |
| 9 | 4.103 | 0.903 | 1.6355 / 23.9 | element 5, asphere |
| 10 | 3.525 | 0.271 | air | asphere |
| 11 | 8.776 | 0.566 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 3.313 | 0.15 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.648 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.455E-03 | 1.226E-02 | -2.2E-02 | 7.152E-03 | 3.858E-03 | -3.661E-03 | -7.239E-05 |
| 2 | 0 | 1.716E-01 | -5.004E-01 | 5.796E-01 | -3.655E-01 | 1.016E-01 | 1.749E-03 | -5.201E-03 |
| 3 | 0 | 1.674E-01 | -4.838E-01 | 6.097E-01 | -3.534E-01 | 5.169E-02 | 3.533E-02 | -1.2E-02 |
| 4 | 0 | 1.517E-04 | -9.23E-02 | 1.697E-01 | -8.613E-02 | -8.11E-03 | 2.114E-02 | -4.294E-03 |
| 5 | 0 | -3.759E-02 | -6.562E-02 | 6.871E-02 | -7.731E-02 | 4.946E-02 | -1.483E-02 | 3.394E-03 |
| 6 | 0 | 2.933E-03 | -1.295E-02 | -3.004E-02 | 1.605E-02 | -9.152E-04 | -1.714E-04 | 8.926E-04 |
| 7 | 0 | -2.689E-02 | 3.86E-02 | -2.248E-02 | 1.278E-03 | 1.513E-03 | 2.827E-03 | -1.302E-03 |
| 8 | 0 | -1.295E-01 | 1.149E-01 | -6.277E-02 | 2.245E-02 | 1.752E-04 | -2.429E-03 | 3.876E-04 |
| 9 | 0 | -1.489E-01 | 6.323E-02 | -3.518E-02 | 1.043E-02 | 6.676E-04 | -1.523E-03 | 2.84E-04 |
| 10 | 0 | -6.335E-02 | 4.619E-03 | 1.332E-04 | -1.418E-04 | 2.01E-05 | 4.305E-07 | -1.431E-07 |
| 11 | 0 | -8.078E-02 | 1.36E-02 | -1.105E-04 | -1.119E-04 | 2.576E-07 | 8.32E-07 | -2.796E-08 |
| 12 | 0 | -8.3E-02 | 1.563E-02 | -1.422E-03 | 1.002E-05 | 4.947E-06 | -8.771E-09 | -1.861E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.75 | mm | 0.019 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
