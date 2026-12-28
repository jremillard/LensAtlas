# Miniature camera lens, 5 elements, 4.089 mm, f/2.41

- lens: US8917457B2/example-4
- source: US8917457B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.089
- f_number: 2.41
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Imaging lens,
imaging optical device, and digital equipment". It has 5 elements and 10 aspheric surfaces. The
focal length is 4.089 mm at f/2.41, with a half field of 35.8 degrees.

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
- Half field: 35.804 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.95 | 0.535 | 1.5447 / 56.15 | element 1, asphere |
| 2 | -38.523 | 0 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | 2.499 | 0.23 | 1.632 / 23.41 | element 2, asphere |
| 5 | 1.392 | 0.726 | air | asphere |
| 6 | 2.405 | 0.396 | 1.5447 / 56.15 | element 3, asphere |
| 7 | 2.468 | 0.408 | air | asphere |
| 8 | -5.418 | 0.645 | 1.5447 / 56.15 | element 4, asphere |
| 9 | -1.76 | 0.25 | air | asphere |
| 10 | 1.536 | 0.474 | 1.53048 / 55.72 | element 5, asphere |
| 11 | 0.919 | 0.735 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.30243 | -2.8002E-03 | -2.9517E-02 | 3.4971E-02 | -3.3248E-02 | 0 | 0 | 0 |
| 2 | -14.013 | -5.523E-02 | 1.4702E-01 | -1.9517E-01 | 7.1396E-02 | 0 | 0 | 0 |
| 4 | -20.622 | -2.7472E-02 | 1.9885E-01 | -2.376E-01 | 1.0061E-01 | -6.8691E-03 | 0 | 0 |
| 5 | -5.642 | 5.8302E-02 | 8.4456E-02 | -5.0109E-02 | -5.3197E-02 | 4.9364E-02 | 0 | 0 |
| 6 | -6.2762 | -3.1708E-02 | 6.187E-03 | -1.4411E-04 | -5.3252E-04 | -1.6564E-04 | 0 | 0 |
| 7 | -4.8687 | -2.513E-02 | -1.0666E-02 | 1.0673E-02 | -5.8414E-03 | 9.5948E-04 | 0 | 0 |
| 8 | -200 | -5.3315E-02 | 3.8504E-02 | -1.7963E-02 | 4.1318E-03 | -2.6521E-04 | 0 | 0 |
| 9 | -1.7424 | -3.7902E-02 | 3.6037E-02 | -1.7731E-02 | 1.0871E-02 | -2.6589E-03 | 1.478E-05 | 4.5854E-05 |
| 10 | -10.849 | -1.5806E-01 | 6.4023E-02 | -1.0627E-02 | 3.6323E-04 | 8.9482E-05 | -7.2474E-06 | 0 |
| 11 | -4.3003 | -9.5804E-02 | 3.6222E-02 | -1.0191E-02 | 1.8946E-03 | -2.0474E-04 | 9.4721E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.089 | mm | 0.0164 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.228 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.804 deg | 3.006 | mm | 0.0601 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
