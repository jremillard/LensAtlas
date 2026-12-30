# Camera lens, 6 elements, 10.26 mm, f/1.65

- lens: US12242135B2/table-19
- source: US12242135B2
- example: Table 19, TABLE-US-00019 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.26
- f_number: 1.65
- half_field_deg: 28.57
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 6
elements and 4 aspheric surfaces. The focal length is 10.26 mm at f/1.65, with a half field of 28.57
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.575 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.587 | 2.54 | 1.776 / 49.6 | element 1, asphere |
| 2 | 61.414 | 2.455 | air | asphere |
| 3 | -15.051 | 0.75 | 1.555 / 45.4 | element 2 |
| 4 | 6.43 | 3.375 | air |  |
| 5 | 9.849 | 2.065 | 1.888 / 40.8 | element 3 |
| 6 | -19.357 | 0.379 | air |  |
| 7 | infinity | 1.613 | air | stop |
| 8 | -7.863 | 0.845 | 1.785 / 24.5 | element 4 |
| 9 | 11.594 | 2.975 | 1.735 / 47.1 | element 5 |
| 10 | -7.346 | 0.1 | air |  |
| 11 | 86.66 | 1.644 | 1.576 / 62.4 | element 6, asphere |
| 12 | -33.583 | 0.52 | air | asphere |
| 13 | infinity | 0.4 | 1.519 / 64.2 |  |
| 14 | infinity | 0.562 | air |  |
| 15 | infinity | 0.4 | 1.519 / 64.2 |  |
| 16 | infinity | 7.378 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.01462E-05 | 1.03259E-06 | 2.11703E-08 | 1.23817E-10 |
| 2 | 0 | -1.06559E-04 | 9.759E-07 | 9.80144E-08 | -1.31001E-09 |
| 11 | 0 | -1.15624E-03 | -4.7036E-05 | -4.73566E-07 | 0 |
| 12 | 2.0204 | -6.15169E-04 | -4.7779E-05 | 9.05485E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.2596 | mm | 0.041 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 28.575 deg | 5.143 | mm | 0.103 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, focal
  length, aspheric terms.
- Short coefficient rows lose their column positions in the text; they are read as belonging to S1
  and S2, which ray tracing supports.
- Index: the patent calls the index Nd, but 3 of the 7 materials are known glasses or plastics that
  have this index for green light (546 to 555 nm), and none fits the d line. For example, 1.519 is
  the glass or plastic with 1.51680 at the d line. So the line named in the patent is probably
  wrong. It is kept here as printed.
