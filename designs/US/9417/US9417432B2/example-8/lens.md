# Miniature camera lens, 5 elements, 4.564 mm, f/2.04

- lens: US9417432B2/example-8
- source: US9417432B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.564
- f_number: 2.04
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 4.564 mm at f/2.04, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.35 | air | stop |
| 2 | 1.974 | 0.678 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -18.69 | 0.047 | air | asphere |
| 4 | 4.428 | 0.2 | 1.6349 / 23.97 | element 2, asphere |
| 5 | 1.859 | 0.517 | air | asphere |
| 6 | -100 | 0.928 | 1.5346 / 56.16 | element 3, asphere |
| 7 | -7.929 | 0.502 | air | asphere |
| 8 | 100 | 0.472 | 1.5348 / 55.66 | element 4, asphere |
| 9 | -2.627 | 0.64 | air | asphere |
| 10 | -19.347 | 0.5 | 1.5348 / 55.66 | element 5, asphere |
| 11 | 1.831 | 0.32 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.539 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.276E-02 | -1.594E-02 | 2.426E-02 | -1.102E-02 | 1.995E-03 | 0 | 0 |
| 3 | 0 | 4.46E-02 | -1.045E-02 | 1.024E-02 | -1.506E-02 | 3.036E-03 | 0 | 0 |
| 4 | 0 | -7.848E-02 | 1.105E-01 | -7.858E-02 | 2.344E-03 | 5.327E-03 | 0 | 0 |
| 5 | 0 | -1.204E-01 | 1.439E-01 | -9.147E-02 | 1.578E-02 | 5.31E-03 | 0 | 0 |
| 6 | 0 | -4.331E-02 | 2.981E-02 | -2.204E-02 | 1.6E-02 | -3.175E-03 | 0 | 0 |
| 7 | 0 | -2.657E-02 | -4.301E-02 | 3.807E-02 | -1.549E-02 | 2.902E-03 | 0 | 0 |
| 8 | 0 | 6.45E-02 | -7.237E-02 | 2.54E-02 | -5.678E-03 | 5.955E-04 | 0 | 0 |
| 9 | -5.889 | 8.477E-02 | -5.589E-02 | 1.184E-02 | 1.365E-04 | -3.111E-04 | 2.591E-05 | 0 |
| 10 | 0 | -8.449E-02 | -2.308E-04 | 1.087E-02 | -3.076E-03 | 3.908E-04 | -2.455E-05 | 6.199E-07 |
| 11 | -5.988 | -6.577E-02 | 1.938E-02 | -4.166E-03 | 6.213E-04 | -6.324E-05 | 3.857E-06 | -1.014E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.564 | mm | 0.0183 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.0 deg | 3.744 | mm | 0.0749 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
