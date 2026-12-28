# Miniature camera lens, 5 elements, 2.86 mm, f/2.42

- lens: US9229195B2/example-5
- source: US9229195B2
- example: Example 5, TABLE-US-00005 in text.md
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
| 1 | infinity | 0.02 | air | stop |
| 2 | 3.822 | 0.577 | 1.544 / 55.57 | element 1, asphere |
| 3 | -1.57 | 0.02 | air | asphere |
| 4 | 5.263 | 0.27 | 1.635 / 23.91 | element 2, asphere |
| 5 | 1.664 | 0.506 | air | asphere |
| 6 | -1.469 | 0.527 | 1.544 / 55.57 | element 3, asphere |
| 7 | -0.955 | 0.02 | air | asphere |
| 8 | 2.3 | 0.29 | 1.544 / 55.57 | element 4, asphere |
| 9 | 2.22 | 0.197 | air | asphere |
| 10 | 2.782 | 0.407 | 1.544 / 55.57 | element 5, asphere |
| 11 | 1.166 | 0.337 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.594 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.216E-01 | -4.832E-01 | 8.908E-01 | -1.474E+00 | 0 | 0 | 0 |
| 3 | -13.99 | -5.117E-01 | 6.659E-01 | -1.382E+00 | 1.725E+00 | -1.157E+00 | 0 | 0 |
| 4 | 0 | -7.483E-02 | -5.771E-02 | 3.084E-01 | -1.671E-01 | 0 | 0 | 0 |
| 5 | -1.921 | -2.646E-02 | 5.2E-02 | -7.917E-02 | 1.337E-01 | -6.729E-02 | 0 | 0 |
| 6 | 0.003687 | 1.899E-01 | -1.164E-01 | 4.195E-01 | -1.945E-01 | -2.092E-01 | 2.255E-01 | -6.184E-02 |
| 7 | -5.985 | -5.739E-01 | 1.013E+00 | -1.26E+00 | 1.186E+00 | -5.615E-01 | 9.72E-02 | 0 |
| 8 | -0.5732 | -2.474E-01 | 1.177E-01 | -2.741E-02 | 0 | 0 | 0 | 0 |
| 9 | 0 | -1.478E-01 | 4.218E-02 | -7.774E-03 | 0 | 0 | 0 | 0 |
| 10 | 0 | -1.049E-01 | 9.023E-03 | 0 | 0 | 0 | 0 | 0 |
| 11 | -3.553 | -1.304E-01 | 7.89E-02 | -4.562E-02 | 1.791E-02 | -4.406E-03 | 5.958E-04 | -3.346E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.86 | mm | 0.0114 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.7 deg | 2.85 | mm | 0.057 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
