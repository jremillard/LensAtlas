# Miniature camera lens, 5 elements, 3.907 mm, f/2.81

- lens: USRE46034E/example-3
- source: USRE46034E
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.907
- f_number: 2.81
- half_field_deg: 32.64
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 5 elements and
9 aspheric surfaces. The focal length is 3.907 mm at f/2.81, with a half field of 32.64 degrees.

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
- Half field: 32.64 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.575 | 0.55 | 1.5247 / 56.2 | element 1, asphere |
| 3 | -7.276 | 0.15 | air | asphere |
| 4 | -3.502 | 0.3 | 1.6142 / 26 | element 2 |
| 5 | -19.883 | 0.28 | air | asphere |
| 6 | -1.831 | 0.28 | 1.585 / 29 | element 3, asphere |
| 7 | -5.761 | 0.36 | air | asphere |
| 8 | 3.4 | 0.85 | 1.5247 / 56.2 | element 4, asphere |
| 9 | -1.611 | 0.3 | air | asphere |
| 10 | -2.619 | 0.33 | 1.5247 / 56.2 | element 5, asphere |
| 11 | 3.153 | 0.3 | air | asphere |
| 12 | infinity | 0.15 | 1.51633 / 64.12 |  |
| 13 | infinity | 0.9013 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.1709914 | 1.904787E-02 | -1.792465E-02 | 0 | 0 |
| 3 | 7.046181 | 2.542724E-03 | -2.853682E-02 | 0 | 0 |
| 5 | 134.1757 | -2.342623E-02 | 1.151604E-02 | 0 | 0 |
| 6 | -2.664785 | -1.221495E-02 | -4.16182E-02 | -3.48028E-03 | 4.7125E-02 |
| 7 | -10.07092 | 3.857254E-03 | 1.729519E-02 | 1.721151E-02 | 1.079714E-02 |
| 8 | -24.40426 | -2.565446E-02 | -8.232621E-03 | -1.561612E-03 | 6.144595E-03 |
| 9 | 0.06497601 | 1.149186E-01 | -3.897702E-02 | 1.270717E-02 | 1.21004E-04 |
| 10 | 1.994817 | 3.657337E-02 | -3.934563E-02 | 1.507533E-02 | -3.504426E-03 |
| 11 | 0.03526177 | -9.6524E-02 | 7.275239E-03 | -1.425736E-03 | -3.842309E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.907 | mm | 0.0156 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
