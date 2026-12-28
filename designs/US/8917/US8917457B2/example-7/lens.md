# Miniature camera lens, 5 elements, 4.674 mm, f/2.4

- lens: US8917457B2/example-7
- source: US8917457B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.674
- f_number: 2.4
- half_field_deg: 37.82
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Imaging lens,
imaging optical device, and digital equipment". It has 5 elements and 10 aspheric surfaces. The
focal length is 4.674 mm at f/2.4, with a half field of 37.82 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.821 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.802 | 0.494 | 1.5447 / 56.15 | element 1, asphere |
| 2 | -33.921 | 0.026 | air | asphere |
| 3 | infinity | 0.104 | air | stop |
| 4 | 4.056 | 0.174 | 1.632 / 23.41 | element 2, asphere |
| 5 | 1.772 | 0.535 | air | asphere |
| 6 | -13.817 | 1.474 | 1.5447 / 56.15 | element 3, asphere |
| 7 | -1.973 | 0.138 | air | asphere |
| 8 | -1.109 | 0.57 | 1.5447 / 56.15 | element 4, asphere |
| 9 | -1.142 | 1.088 | air | asphere |
| 10 | -4.925 | 0.101 | 1.5447 / 56.15 | element 5, asphere |
| 11 | 2.676 | 0.85 | air | asphere |
| 12 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.4494 | -2.0675E-02 | 3.4502E-03 | -3.7039E-02 | 3.0031E-02 | -8.9832E-03 | -6.0167E-03 |
| 2 | 38.806 | 4.783E-02 | -2.0202E-02 | -1.5612E-02 | 7.4281E-02 | -7.6583E-02 | 3.0094E-02 |
| 4 | 8.0054 | -7.2189E-02 | 5.1454E-02 | -4.3572E-02 | -3.7166E-03 | 2.4544E-02 | -1.8277E-02 |
| 5 | -4.2233 | 6.335E-03 | 6.1293E-02 | -1.7995E-02 | -2.3268E-02 | 3.2905E-02 | -9.0891E-03 |
| 6 | 20.158 | -2.7167E-02 | -1.0473E-02 | 1.0361E-02 | -1.2915E-02 | 4.8233E-03 | -1.6976E-04 |
| 7 | -0.57989 | 7.3106E-03 | -6.4602E-03 | -1.9538E-03 | 2.4382E-03 | -1.5009E-03 | 3.299E-04 |
| 8 | -0.66883 | 8.6117E-02 | 1.4279E-02 | -1.9085E-03 | -7.2561E-04 | 3.3724E-04 | 2.1047E-05 |
| 9 | -2.0466 | -1.1752E-02 | 1.8208E-02 | -1.6848E-03 | 2.0672E-04 | -1.1326E-04 | 1.287E-05 |
| 10 | -45.862 | -4.7751E-02 | 3.7485E-03 | 6.3223E-04 | -3.7113E-05 | -7.6642E-06 | 5.7451E-07 |
| 11 | -13.092 | -3.7318E-02 | 6.357E-03 | -1.1595E-03 | 1.5802E-04 | -1.242E-05 | 4.2058E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.674 | mm | 0.0187 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.046 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.821 deg | 3.658 | mm | 0.0732 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
