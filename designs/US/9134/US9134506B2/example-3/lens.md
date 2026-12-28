# Miniature camera lens, 5 elements, 3.19 mm, f/2.5

- lens: US9134506B2/example-3
- source: US9134506B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.19
- f_number: 2.5
- half_field_deg: 42.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.19 mm at f/2.5, with a half field of 42.9 degrees.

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
- Half field: 42.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14 | air | stop |
| 2 | 1.186 | 0.44 | 1.544 / 55.6 | element 1, asphere |
| 3 | -10.62 | 0.03 | air | asphere |
| 4 | -4.854 | 0.25 | 1.638 / 23.3 | element 2, asphere |
| 5 | 4.589 | 0.214 | air | asphere |
| 6 | 6.439 | 0.372 | 1.535 / 56.1 | element 3, asphere |
| 7 | 5.148 | 0.259 | air | asphere |
| 8 | -3.178 | 0.383 | 1.544 / 55.6 | element 4, asphere |
| 9 | -0.997 | 0.438 | air | asphere |
| 10 | -3.606 | 0.258 | 1.525 / 56 | element 5, asphere |
| 11 | 1.294 | 0.2 | air | asphere |
| 12 | infinity | 0.1 | 1.517 / 64.2 |  |
| 13 | infinity | 0.566 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.9967 | 1.679E-02 | -1.404E-01 | 9.485E-02 | -1.274E+00 | 0 | 0 | 0 |
| 3 | 0 | -8.358E-02 | -1.719E-01 | 1.5E-02 | -1.034E+00 | 1.251E+00 | 0 | 0 |
| 4 | 0 | 2.357E-01 | 2.274E-01 | -2.298E-01 | -1.029E+00 | 3.089E+00 | 0 | 0 |
| 5 | 0 | 2.833E-01 | 4.201E-01 | -4.506E-01 | 2.221E-01 | 2.297E+00 | -1.953E+00 | 0 |
| 6 | 0 | -3.164E-01 | 1.427E-01 | 2.082E-01 | -3.453E-01 | -2.159E-01 | 4.198E-02 | 1.585E+00 |
| 7 | 0.9156 | -1.971E-01 | -8.343E-02 | 6.876E-02 | -1.074E-01 | 6.711E-02 | 8.789E-02 | -6.472E-02 |
| 8 | -17.13 | 1.202E-01 | -1.585E-01 | -9.346E-02 | 4.79E-02 | -2.388E-02 | 6.872E-03 | 0 |
| 9 | -4.159 | 3.945E-03 | 1.515E-01 | -1.821E-01 | 8.369E-02 | -1.243E-02 | -4.632E-04 | 0 |
| 10 | 0 | -2.247E-01 | 7.433E-02 | 7.767E-04 | 2.755E-04 | -3.037E-04 | -1.001E-04 | 0 |
| 11 | -11.88 | -1.773E-01 | 8.498E-02 | -2.959E-02 | 4.848E-03 | -3.135E-04 | 2.946E-05 | -1.315E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.19 | mm | 0.0128 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.9 deg | 2.96 | mm | 0.0592 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
