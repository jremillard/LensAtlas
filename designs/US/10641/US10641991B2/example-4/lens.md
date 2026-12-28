# Miniature camera lens, 6 elements, 4.98 mm, f/2.1

- lens: US10641991B2/example-4
- source: US10641991B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.98
- f_number: 2.1
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.98 mm at f/2.1, with a half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.855 | 0.655 | 1.5348 / 55.7 | element 1, stop, asphere |
| 2 | -66.577 | 0.026 | air | asphere |
| 3 | 5.152 | 0.191 | 1.6422 / 22.4 | element 2, asphere |
| 4 | 2.219 | 0.432 | air | asphere |
| 5 | 18.642 | 0.688 | 1.5348 / 55.7 | element 3, asphere |
| 6 | -8.756 | 0.272 | air | asphere |
| 7 | -2.5 | 0.436 | 1.5348 / 55.7 | element 4, asphere |
| 8 | -1.884 | 0.476 | air | asphere |
| 9 | 58.596 | 0.699 | 1.6142 / 25.6 | element 5, asphere |
| 10 | 11.357 | 0.373 | air | asphere |
| 11 | -2.641 | 0.6 | 1.5348 / 55.7 | element 6, asphere |
| 12 | -55.625 | 0.1 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.587 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.841E-04 | 7.682E-03 | -6.835E-03 | 4.289E-03 | -2.449E-03 | 1.571E-03 | 8.575E-07 |
| 2 | 0 | -4.886E-02 | 2.163E-01 | -3.662E-01 | 3.9E-01 | -2.636E-01 | 1.083E-01 | -2.081E-02 |
| 3 | 0 | -1.475E-01 | 3.35E-01 | -4.45E-01 | 3.714E-01 | -1.629E-01 | 2.831E-02 | -1.803E-03 |
| 4 | 0 | -1.039E-01 | 1.504E-01 | -1.06E-01 | 2.238E-02 | 6.501E-02 | -5.158E-02 | 9.542E-03 |
| 5 | 0 | -4.817E-02 | -7.479E-03 | -2.708E-02 | 5.085E-02 | -4.343E-02 | 2.453E-02 | -5.828E-03 |
| 6 | 0 | -8.298E-02 | 2.853E-03 | -4.939E-02 | -3.556E-03 | 6.623E-02 | -4.494E-02 | 8.469E-03 |
| 7 | 0 | -3.202E-02 | 1.096E-01 | -1.697E-01 | 1.236E-01 | -3.331E-02 | -8.56E-04 | 2.205E-04 |
| 8 | 0 | 2.788E-02 | 8.667E-02 | -4.254E-02 | 1.436E-02 | -4.739E-03 | 7.952E-04 | 4.294E-06 |
| 9 | 0 | -1.128E-01 | 1.029E-01 | -5.579E-02 | 1.171E-02 | 3.951E-04 | -9.043E-04 | 1.654E-04 |
| 10 | 0 | -1.451E-01 | 8.604E-02 | -2.652E-02 | 2.675E-03 | 4.052E-04 | -1.204E-04 | 8.3E-06 |
| 11 | 0 | -6.164E-02 | 3.899E-02 | -7.536E-03 | 7.322E-04 | -1.169E-05 | -6.507E-06 | 6.17E-07 |
| 12 | 0 | 5.583E-03 | -4.893E-03 | 7.963E-04 | -3.229E-05 | -3.434E-06 | 3.309E-07 | -8.509E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.98 | mm | 0.0199 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.386 | mm | 0.0271 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.226 | mm | 0.0498 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.239 | mm | 0.0899 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.48 | mm | 0.0918 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -23.065 | mm | 0.185 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.205 | mm | 0.0416 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
