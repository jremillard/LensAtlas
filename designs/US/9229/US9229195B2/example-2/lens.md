# Miniature camera lens, 5 elements, 2.86 mm, f/2.42

- lens: US9229195B2/example-2
- source: US9229195B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.86
- f_number: 2.42
- half_field_deg: 44.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 2.86 mm at f/2.42, with a half field of 44.7 degrees.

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
- Half field: 44.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.021 | air | stop |
| 2 | 5.417 | 0.742 | 1.544 / 55.57 | element 1, asphere |
| 3 | -1.269 | 0.025 | air | asphere |
| 4 | 7.599 | 0.28 | 1.635 / 23.91 | element 2, asphere |
| 5 | 1.661 | 0.558 | air | asphere |
| 6 | -1.484 | 0.644 | 1.544 / 55.57 | element 3, asphere |
| 7 | -0.865 | 0.025 | air | asphere |
| 8 | 3.261 | 0.315 | 1.535 / 56.16 | element 4, asphere |
| 9 | 4.254 | 0.062 | air | asphere |
| 10 | 7.279 | 0.41 | 1.535 / 56.16 | element 5, asphere |
| 11 | 1.2087 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.683 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -6.441E-02 | -6.054E-01 | 1.635E+00 | -2.117E+00 | 0 | 0 | 0 |
| 3 | -10.9 | -4.927E-01 | 7.384E-01 | -1.369E+00 | 1.826E+00 | -1.176E+00 | 0 | 0 |
| 4 | 0 | -1.1E-01 | -5.458E-02 | 3.684E-01 | -2.901E-01 | 4.037E-02 | 0 | 0 |
| 5 | -9.511 | 3.777E-03 | 5.149E-02 | -1.095E-01 | 1.176E-01 | -4.986E-02 | -6.136E-03 | 0 |
| 6 | 0.2626 | 1.06E-01 | -1.048E-01 | 4.312E-01 | -1.929E-01 | -2.099E-01 | 2.244E-01 | -6.216E-02 |
| 7 | -4.52 | -5.86E-01 | 9.733E-01 | -1.273E+00 | 1.186E+00 | -5.592E-01 | 1.028E-01 | 0 |
| 8 | -3.711 | -2.448E-01 | 1.326E-01 | -3.061E-02 | 0 | 0 | 0 | 0 |
| 9 | 0 | -1.228E-01 | 4.712E-02 | -7.851E-03 | 0 | 0 | 0 | 0 |
| 10 | 0 | -4.596E-02 | 3.492E-03 | 9.269E-06 | 0 | 0 | 0 | 0 |
| 11 | -4.851 | -1.185E-01 | 7.877E-02 | -4.543E-02 | 1.781E-02 | -4.399E-03 | 5.91E-04 | -3.239E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.86 | mm | 0.0114 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.7 deg | 2.85 | mm | 0.057 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
