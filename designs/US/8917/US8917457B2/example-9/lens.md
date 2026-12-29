# Miniature camera lens, 5 elements, 4.086 mm, f/2.4

- lens: US8917457B2/example-9
- source: US8917457B2
- example: Example 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.086
- f_number: 2.4
- half_field_deg: 35.88
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Imaging lens,
imaging optical device, and digital equipment". It has 5 elements and 10 aspheric surfaces. The
focal length is 4.086 mm at f/2.4, with a half field of 35.88 degrees.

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
- Half field: 35.879 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.057 | air |  |
| 2 | 1.921 | 0.469 | 1.5447 / 56.15 | element 1, asphere |
| 3 | -34.673 | 0.05 | air | asphere |
| 4 | 2.652 | 0.254 | 1.632 / 23.41 | element 2, asphere |
| 5 | 1.426 | 0.892 | air | asphere |
| 6 | 3.4 | 0.376 | 1.5447 / 56.15 | element 3, asphere |
| 7 | 2.865 | 0.433 | air | asphere |
| 8 | 4.708 | 0.573 | 1.5447 / 56.15 | element 4, asphere |
| 9 | -3.65 | 0.369 | air | asphere |
| 10 | 1.093 | 0.305 | 1.53048 / 55.72 | element 5, asphere |
| 11 | 0.703 | 0.784 | air | asphere |
| 12 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.94072 | -1.5178E-02 | -3.4382E-02 | 3.1922E-02 | -3.1223E-02 | 0 | 0 | 0 |
| 3 | -47.792 | -2.7874E-02 | 8.1114E-02 | -9.4258E-02 | 2.7622E-02 | 0 | 0 | 0 |
| 4 | -13.602 | -5.6723E-02 | 1.5657E-01 | -1.9131E-01 | 1.2326E-01 | -2.6768E-02 | 0 | 0 |
| 5 | -5.5733 | 7.6697E-02 | 1.9309E-03 | -3.1273E-02 | 4.524E-02 | -1.5008E-02 | 0 | 0 |
| 6 | -26.51 | -6.26E-03 | -7.0612E-03 | 9.761E-03 | -2.8998E-03 | 1.7645E-04 | 0 | 0 |
| 7 | -34.007 | -1.128E-02 | -3.2006E-02 | 1.6244E-02 | -1.5676E-03 | -2.5106E-04 | 0 | 0 |
| 8 | 1.2789 | -1.9079E-02 | 8.1776E-03 | -9.2882E-03 | -1.4966E-03 | 6.8284E-04 | 0 | 0 |
| 9 | -14.28 | -2.0035E-02 | 5.2674E-02 | -3.5919E-02 | 9.292E-03 | -1.4655E-03 | 1.9167E-04 | -1.1978E-05 |
| 10 | -7.6414 | -2.0633E-01 | 7.3595E-02 | -1.1247E-02 | 2.7261E-04 | 1.1472E-04 | -9.0823E-06 | 0 |
| 11 | -3.7733 | -1.2702E-01 | 4.7967E-02 | -1.1727E-02 | 1.7552E-03 | -1.5132E-04 | 5.7473E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.086 | mm | 0.0163 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.187 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.879 deg | 3.006 | mm | 0.0601 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
