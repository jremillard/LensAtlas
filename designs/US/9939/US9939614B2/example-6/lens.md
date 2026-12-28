# Miniature camera lens, 6 elements, 4.81 mm, f/2.4

- lens: US9939614B2/example-6
- source: US9939614B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.81
- f_number: 2.4
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens for forming an image on
an imaging element". It has 6 elements and 12 aspheric surfaces. The focal length is 4.81 mm at
f/2.4, with a half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.842 | 0.575 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 7.266 | 0.335 | air | stop, asphere |
| 3 | -4.093 | 0.388 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -1.804 | 0.05 | air | asphere |
| 5 | -3.756 | 0.529 | 1.6355 / 23.9 | element 3, asphere |
| 6 | 14.204 | 0.25 | air | asphere |
| 7 | 8.1 | 0.412 | 1.5346 / 56.1 | element 4, asphere |
| 8 | 4.557 | 0.287 | air | asphere |
| 9 | 4.075 | 0.832 | 1.6142 / 26 | element 5, asphere |
| 10 | 3.525 | 0.137 | air | asphere |
| 11 | 2.845 | 1.16 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 2.837 | 0.25 | air | asphere |
| 13 | infinity | 0.2 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.598 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.565E-03 | -7.583E-03 | 5.292E-03 | 7.267E-03 | -1.791E-02 | 8.414E-03 | -1.337E-03 |
| 2 | 0 | -8.223E-03 | -1.262E-02 | 7.831E-03 | 6.333E-03 | -9.244E-04 | -2.581E-02 | 2.177E-02 |
| 3 | 0 | -5.651E-02 | 1.536E-01 | -3.153E-01 | 4.294E-01 | -2.195E-01 | -2.262E-02 | 4.223E-02 |
| 4 | 0 | 1.18E-01 | -1.005E-01 | 1.029E-01 | -6.2E-02 | 4.647E-02 | -3.884E-02 | 3.229E-03 |
| 5 | 0 | 6.45E-02 | -1.594E-01 | 1.428E-01 | -6.683E-02 | -7.35E-02 | 1.102E-01 | -5.785E-02 |
| 6 | 0 | -4.423E-02 | -2.042E-03 | -8.354E-03 | 1.835E-02 | -3.205E-03 | -6.587E-03 | 2.947E-03 |
| 7 | 0 | -5.452E-02 | -1.95E-04 | 6.967E-03 | 5.352E-03 | -1.721E-03 | 3.532E-04 | -7.046E-05 |
| 8 | 0 | -9.743E-02 | 7.161E-03 | 2.532E-05 | 3.199E-04 | 4.7E-06 | -3.275E-05 | 2.53E-04 |
| 9 | 0 | -4.425E-02 | -2.57E-02 | 4.511E-03 | -3.12E-04 | -3.774E-03 | 1.613E-03 | -4.085E-04 |
| 10 | 0 | -6.716E-02 | 4.534E-03 | -2.137E-03 | -5.641E-06 | 1.019E-04 | 2.893E-06 | 9.273E-07 |
| 11 | 0 | -1.273E-01 | 6.786E-03 | 2.283E-03 | 1.014E-04 | -7.45E-06 | -5.377E-06 | -3.593E-07 |
| 12 | 0 | -5.471E-02 | 1.899E-03 | 6.8E-04 | -1.062E-04 | 2.142E-06 | 1.033E-07 | -9.696E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.81 | mm | 0.0192 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
