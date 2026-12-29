# Miniature camera lens, 4 elements, 4.096 mm, f/2.4

- lens: US8917457B2/example-11
- source: US8917457B2
- example: Example 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.096
- f_number: 2.4
- half_field_deg: 35.88
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Imaging lens,
imaging optical device, and digital equipment". It has 4 elements and 8 aspheric surfaces. The focal
length is 4.096 mm at f/2.4, with a half field of 35.88 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.877 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.061 | air |  |
| 2 | 1.783 | 0.497 | 1.53048 / 55.72 | element 1, asphere |
| 3 | -705.728 | 0.05 | air | asphere |
| 4 | 2.173 | 0.204 | 1.632 / 23.41 | element 2, asphere |
| 5 | 1.29 | 1.041 | air | asphere |
| 6 | 32.794 | 0.673 | 1.5447 / 56.15 | element 3, asphere |
| 7 | -2.897 | 0.823 | air | asphere |
| 8 | 2.117 | 0.493 | 1.53048 / 55.72 | element 4, asphere |
| 9 | 1.044 | 0.575 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.193 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.42324 | 6.9914E-03 | -1.169E-02 | 1.0573E-02 | 1.3862E-02 | 4.185E-03 | -2.3573E-03 | 0 |
| 3 | 50 | 3.7893E-02 | -6.1868E-02 | 9.052E-02 | -1.7986E-05 | 1.435E-02 | -1.8891E-02 | 0 |
| 4 | -5.9167 | -5.7113E-02 | -4.6979E-02 | 9.4007E-02 | 7.3076E-03 | -1.471E-02 | -1.9858E-02 | 0 |
| 5 | -2.9203 | -1.003E-02 | 2.3572E-02 | -1.8571E-02 | 6.2285E-02 | -2.7352E-02 | -4.9821E-03 | 0 |
| 6 | -50 | 8.995E-03 | -1.502E-02 | 1.3386E-02 | -3.7576E-03 | 4.886E-04 | -1.4986E-05 | 0 |
| 7 | -8.2384 | -6.8031E-02 | 4.8191E-02 | -3.4181E-02 | 1.7251E-02 | -3.3265E-03 | 2.0354E-05 | 4.6061E-05 |
| 8 | -17.814 | -1.8346E-01 | 3.9447E-02 | -2.3698E-03 | 2.004E-04 | -1.4068E-04 | 1.408E-05 | 0 |
| 9 | -4.9876 | -8.7994E-02 | 2.904E-02 | -8.1125E-03 | 1.4869E-03 | -1.4905E-04 | 5.9674E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.096 | mm | 0.0164 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.98 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.877 deg | 3.006 | mm | 0.0601 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
