# Miniature camera lens, 4 elements, 3.269 mm, f/2.4

- lens: US8508865B2/table-9
- source: US8508865B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.269
- f_number: 2.4
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Japan R D Center from the patent "Imaging lens". It has
4 elements and 8 aspheric surfaces. The focal length is 3.269 mm at f/2.4, with a half field of 34.6
degrees.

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
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 1.613 | 0.593 | 1.544 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -5.992 | 0.06 | air | 2 in the patent, asphere |
| 4 | 43.507 | 0.346 | 1.64 / 23.4 | 3 in the patent, element 2, asphere |
| 5 | 2.352 | 0.631 | air | 4 in the patent, asphere |
| 6 | -2.229 | 0.548 | 1.544 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.84 | 0.268 | air | 6 in the patent, asphere |
| 8 | 3.907 | 0.388 | 1.544 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.856 | 0.5 | air | 8 in the patent, asphere |
| 10 | infinity | 0.3 | 1.517 / 64.17 | 9 in the patent |
| 11 | infinity | 0.4 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.80477 | 4.3553E-03 | -1.2756E-02 | -3.6843E-02 | -3.1766E-02 | 0 |
| 3 | -108.47 | -5.844E-02 | -1.2761E-01 | 1.6705E-01 | -1.0195E-01 | 0 |
| 4 | 0 | 4.3374E-02 | -3.2744E-01 | 5.0289E-01 | -1.8573E-01 | 0 |
| 5 | 4.1238 | 1.5815E-02 | -1.6029E-01 | 1.6373E-01 | -4.0825E-02 | 0 |
| 6 | -3.2239 | 4.2801E-02 | -1.2917E-01 | 1.1601E-01 | -7.9895E-02 | 1.5579E-02 |
| 7 | -3.9619 | -1.165E-01 | 3.6285E-02 | -2.1487E-03 | 2.242E-02 | -3.8709E-03 |
| 8 | 0.59931 | -2.0823E-01 | 6.7769E-02 | 5.8513E-03 | -8.1083E-03 | 1.272E-03 |
| 9 | -6.2852 | -1.3091E-01 | 5.1653E-02 | -1.6715E-02 | 3.251E-03 | -3.1093E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.269 | mm | 0.0131 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
