# Miniature camera lens, 6 elements, 7.5 mm, f/1.87

- lens: US9063320B2/embodiment-4
- source: US9063320B2
- example: Embodiment 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.5
- f_number: 1.87
- half_field_deg: 32.81
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographic lens and
photographic apparatus using the same". It has 6 elements and 10 aspheric surfaces. The focal length
is 7.5 mm at f/1.87, with a half field of 32.81 degrees.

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
- Half field: 32.81 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.257 | 1.42 | 1.544 / 56.11 | element 1, asphere |
| 2 | -137.671 | 0.18 | air | stop, asphere |
| 3 | 7.944 | 0.6 | 1.651 / 21.54 | element 2, asphere |
| 4 | 3.35 | 0.529 | air | asphere |
| 5 | -36.24 | 0.55 | 1.544 / 56.11 | element 3 |
| 6 | -30.39 | 0.04 | air |  |
| 7 | 9.407 | 0.746 | 1.544 / 56.11 | element 4, asphere |
| 8 | 15.638 | 0.644 | air | asphere |
| 9 | -9.571 | 1.6 | 1.531 / 55.75 | element 5, asphere |
| 10 | -1.719 | 0.203 | air | asphere |
| 11 | -17.662 | 0.9 | 1.544 / 56.11 | element 6, asphere |
| 12 | 1.974 | 0.555 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 0.3 | air |  |
| 15 | infinity | 0.5 | 1.517 / 64.2 |  |
| 16 | infinity | 0.531 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.633E-04 | 1.9199E-04 | 1.4364E-05 | 8.6656E-06 | 0 | 0 |
| 2 | 0 | -3.3119E-03 | 4.371E-03 | -1.0035E-03 | 6.6622E-05 | 0 | 0 |
| 3 | 0 | -2.3187E-02 | 9.9779E-03 | -2.4587E-03 | 1.8368E-04 | 0 | 0 |
| 4 | 0 | -2.4132E-02 | 8.4223E-03 | -1.9513E-03 | 1.8146E-04 | 0 | 0 |
| 7 | 0 | -1.2824E-02 | 2.6316E-04 | 1.9175E-04 | -3.2604E-05 | 0 | 0 |
| 8 | 0 | -9.165E-03 | -3.1691E-05 | 0 | 0 | 0 | 0 |
| 9 | 0 | -3.8954E-03 | 1.1601E-04 | -5.8395E-04 | 1.1353E-04 | -1.029E-05 | 0 |
| 10 | -4.4971 | -1.4747E-02 | 2.2788E-03 | -3.8762E-04 | 3.2274E-05 | -2.987E-07 | 0 |
| 11 | -651.12 | -1.5498E-02 | 9.3667E-04 | 3.3879E-05 | -3.4688E-06 | 6.3697E-08 | 0 |
| 12 | -7.4259 | -1.0789E-02 | 1.1325E-03 | -1.0702E-04 | 6.1849E-06 | -2.089E-07 | 3.3683E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.5 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  distance to the image.
