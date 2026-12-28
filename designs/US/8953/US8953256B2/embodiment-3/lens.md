# Miniature camera lens, 5 elements, 4.106 mm, f/2.25

- lens: US8953256B2/embodiment-3
- source: US8953256B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.106
- f_number: 2.25
- half_field_deg: 34.48
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 4.106 mm at f/2.25, with a half field of 34.48
degrees.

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
- Half field: 34.48 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.81 | 0.619 | 1.5346 / 56.16 | element 1, asphere |
| 2 | -4.61 | 0.094 | air | stop, asphere |
| 3 | -2.073 | 0.28 | 1.6355 / 23.91 | element 2, asphere |
| 4 | -87.461 | 0.102 | air | asphere |
| 5 | 1.407 | 0.28 | 1.6355 / 23.91 | element 3, asphere |
| 6 | 1.608 | 0.712 | air | asphere |
| 7 | -2.47 | 0.724 | 1.5346 / 56.16 | element 4, asphere |
| 8 | -0.977 | 0.079 | air | asphere |
| 9 | -10.924 | 0.681 | 1.5094 / 55.87 | element 5, asphere |
| 10 | 1.38 | 0.3 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.824 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.011 | -5.775E-02 | 2.481E-02 | -1.504E-01 | 1.673E-01 | -1.622E-01 | 4.692E-02 | 6.525E-03 |
| 2 | 0 | 2.388E-02 | -8.027E-02 | 5.72E-02 | -6.533E-02 | 2.832E-02 | 3.545E-02 | -2.914E-02 |
| 3 | 0 | 3.002E-01 | -3.518E-01 | 3.153E-01 | 7.583E-02 | -4.523E-01 | 4.784E-01 | -1.833E-01 |
| 4 | 0 | -6.536E-03 | 1.149E-02 | 1.648E-02 | -1.86E-02 | 7.241E-02 | -4.913E-02 | -6.77E-03 |
| 5 | 0 | -3.004E-01 | 1.128E-01 | -3.398E-01 | 4.979E-01 | -2.572E-01 | 2.945E-02 | -2.653E-03 |
| 6 | 0 | -1.277E-02 | -2.647E-01 | 2.234E-01 | 2.36E-02 | -9.692E-02 | 3.891E-02 | -3.696E-03 |
| 7 | 0 | 2.645E-02 | 3.372E-03 | -3.2E-02 | 1.373E-01 | -1.82E-01 | 1.072E-01 | -2.646E-02 |
| 8 | -0.6298 | 2.635E-01 | -1.899E-01 | 1.494E-01 | -3.424E-02 | 5.082E-04 | -2.247E-03 | 9.65E-04 |
| 9 | 0 | -5.716E-02 | 9.641E-03 | 1.923E-02 | -1.11E-02 | 2.512E-03 | -2.322E-04 | 2.152E-06 |
| 10 | -8.767 | -8.868E-02 | 4.785E-02 | -2.236E-02 | 7.197E-03 | -1.491E-03 | 1.763E-04 | -9.007E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.106 | mm | 0.0164 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.515 | mm | 0.0201 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.345 | mm | 0.0268 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.586 | mm | 0.0207 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.48 deg | 2.87 | mm | 0.0574 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
