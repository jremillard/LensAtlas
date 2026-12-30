# Miniature camera lens, 5 elements, 3.81 mm, f/2.54

- lens: US8467137B2/example-5
- source: US8467137B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.81
- f_number: 2.54
- half_field_deg: 37.09
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Imaging lens unit". It has 5 elements
and 10 aspheric surfaces. The focal length is 3.81 mm at f/2.54, with a half field of 37.09 degrees.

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
- Half field: 37.0904 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.779 | 0.605 | 1.535 / 56.2 | 1 in the patent, element 1, asphere |
| 3 | -4.255 | 0.025 | air | 2 in the patent, asphere |
| 4 | 5.162 | 0.29 | 1.614 / 25.6 | 3 in the patent, element 2, asphere |
| 5 | 1.466 | 0.36 | air | 4 in the patent, asphere |
| 6 | 8.068 | 0.46 | 1.535 / 56.2 | 5 in the patent, element 3, asphere |
| 7 | 7.62 | 0.3 | air | 6 in the patent, asphere |
| 8 | -7.26 | 0.66 | 1.535 / 56.2 | 7 in the patent, element 4, asphere |
| 9 | -0.849 | 0.16 | air | 8 in the patent, asphere |
| 10 | -3.179 | 0.47 | 1.535 / 56.2 | 9 in the patent, element 5, asphere |
| 11 | 1.242 | 0.7 | air | 10 in the patent, asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 | 11 in the patent |
| 13 | infinity | 0.324 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.253 | 2.267E-02 | -3.731E-03 | -8.286E-02 | 0 | 0 | 0 |
| 3 | 0 | 8.325E-02 | -2.496E-01 | 9.927E-02 | 0 | 0 | 0 |
| 4 | 0 | -3.343E-02 | 6.164E-02 | -2.495E-01 | 2.337E-01 | 0 | 0 |
| 5 | -3.902 | -3.845E-02 | 3.828E-01 | -6.47E-01 | 5.49E-01 | -1.653E-01 | 0 |
| 6 | 0 | -1.472E-01 | 5.881E-02 | 4.979E-02 | -4.81E-02 | 1.32E-02 | 0 |
| 7 | 0 | -1.657E-01 | 4.461E-02 | -9.158E-02 | 4.907E-02 | 4.102E-03 | 0 |
| 8 | 0 | -1.068E-01 | 1.447E-01 | -1.734E-01 | 4.856E-02 | 5.291E-03 | 0 |
| 9 | -3.631 | -1.207E-01 | 1.977E-01 | -1.008E-01 | 2.428E-02 | -2.405E-03 | 0 |
| 10 | 0 | 2.545E-02 | -1.127E-04 | 0 | 0 | 0 | 0 |
| 11 | -10.11 | -8.615E-02 | 4.142E-02 | -1.612E-02 | 3.7E-03 | -4.699E-04 | 2.528E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8096 | mm | 0.0152 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, number of
  surfaces.
