# Miniature camera lens, 5 elements, 4.514 mm, f/2.81

- lens: US8917457B2/example-3
- source: US8917457B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.514
- f_number: 2.81
- half_field_deg: 38.84
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Imaging lens,
imaging optical device, and digital equipment". It has 5 elements and 10 aspheric surfaces. The
focal length is 4.514 mm at f/2.81, with a half field of 38.84 degrees.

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
- Half field: 38.845 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.41 | 0.456 | 1.5447 / 56.15 | element 1, asphere |
| 2 | 10 | 0.055 | air | asphere |
| 3 | infinity | 0.06 | air | stop |
| 4 | 4.97 | 0.101 | 1.632 / 23.41 | element 2, asphere |
| 5 | 2.1 | 0.573 | air | asphere |
| 6 | -4.602 | 0.679 | 1.5447 / 56.15 | element 3, asphere |
| 7 | -2.249 | 0.309 | air | asphere |
| 8 | -1.097 | 0.558 | 1.5447 / 56.15 | element 4, asphere |
| 9 | -1.012 | 0.988 | air | asphere |
| 10 | -3.92 | 0.151 | 1.5447 / 56.15 | element 5, asphere |
| 11 | 3.44 | 0.925 | air | asphere |
| 12 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.1862 | -2.6373E-02 | -3.7904E-02 | 7.6044E-03 | -3.6277E-02 | 4.8617E-02 | -7.4729E-02 |
| 2 | -50 | 3.0971E-02 | 5.9684E-04 | 8.0563E-02 | -9.6559E-02 | 3.0944E-02 | 1.0028E-01 |
| 4 | 13.839 | -2.761E-02 | 6.0322E-02 | -1.2309E-01 | 1.0005E-01 | -6.2515E-02 | -7.3769E-02 |
| 5 | -1.2066 | 4.5407E-02 | 9.3364E-02 | -1.8448E-02 | -6.2809E-02 | 1.1871E-01 | -1.2456E-02 |
| 6 | 17.748 | -1.2819E-02 | -3.9045E-02 | 5.5413E-02 | -8.3289E-03 | -4.4816E-02 | 4.303E-02 |
| 7 | 0.18331 | -7.1773E-03 | -4.0389E-02 | 1.6968E-02 | 1.7457E-05 | -1.6744E-02 | 8.42E-03 |
| 8 | -0.58658 | 2.4134E-02 | 3.8271E-02 | 7.4975E-03 | -1.0439E-02 | -2.1564E-03 | 2.9975E-03 |
| 9 | -2.5007 | -1.1156E-01 | 6.5299E-02 | -1.2934E-04 | -2.6948E-03 | -4.2331E-04 | 1.6432E-04 |
| 10 | -53.031 | -3.4571E-02 | 2.3977E-03 | 5.5234E-04 | -3.8017E-05 | -5.3784E-06 | 4.5227E-07 |
| 11 | -16.695 | -3.787E-02 | 5.5314E-03 | -1.1633E-03 | 1.8755E-04 | -1.8507E-05 | 8.2874E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.514 | mm | 0.0181 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.133 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.845 deg | 3.658 | mm | 0.0732 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
