# Miniature camera lens, 6 elements, 4.05 mm, f/2.2

- lens: US10598901B2/embodiment-1
- source: US10598901B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.05
- f_number: 2.2
- half_field_deg: 43.65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.05 mm at f/2.2, with a half field of
43.65 degrees.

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
- Half field: 43.645 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop in the patent, stop |
| 2 | 2.102 | 0.412 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 10.855 | 0.04 | air | 2 in the patent, asphere |
| 4 | 4.663 | 0.25 | 1.8081 / 22.76 | 3 in the patent, element 2, asphere |
| 5 | 3.436 | 0.391 | air | 4 in the patent, asphere |
| 6 | -3.904 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -12.807 | 0.062 | air | 6 in the patent, asphere |
| 8 | 7.573 | 0.493 | 1.713 / 53.87 | 7 in the patent, element 4, asphere |
| 9 | -11.746 | 0.772 | air | 8 in the patent, asphere |
| 10 | 13.058 | 0.598 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.222 | 0.815 | air | 10 in the patent, asphere |
| 12 | -1.61 | 0.31 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.774 | 0.13 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.14191 | 1.3972E-02 | 7.6821E-03 | -1.2686E-02 | 1.8541E-02 | -4.6133E-03 | -2.3693E-03 | 3.6673E-03 |
| 3 | -48.777 | 9.0196E-03 | -1.6509E-03 | 2.0747E-02 | -3.6156E-04 | -1.1507E-02 | 1.0042E-02 | 6.8687E-03 |
| 4 | -16.811 | -2.8275E-02 | -5.087E-03 | 1.4637E-02 | 1.026E-02 | -5.6307E-04 | -2.8711E-03 | 1.6246E-03 |
| 5 | 0.35821 | -6.1776E-02 | -1.1208E-02 | 1.243E-04 | 2.5529E-03 | 3.1062E-03 | 5.8363E-03 | -9.8756E-03 |
| 6 | 9.7293 | -1.4901E-02 | -2.067E-02 | -2.1562E-02 | 4.388E-03 | -8.6344E-03 | -1.3383E-02 | 1.6952E-02 |
| 7 | 58.528 | -3.6852E-02 | 4.3914E-02 | 1.4907E-02 | -2.0548E-02 | 1.391E-03 | -2.6834E-03 | 2.9037E-03 |
| 8 | 2.3986 | -9.612E-02 | 5.2648E-02 | -2.1227E-03 | -2.5709E-03 | -1.1028E-04 | -2.3508E-04 | 3.1055E-04 |
| 9 | -7.5964 | -6.9137E-02 | -2.1373E-03 | -7.6175E-04 | 3.4153E-03 | -3.3817E-04 | 1.5444E-04 | 1.9559E-04 |
| 10 | 43.265 | -2.5056E-02 | 3.5755E-03 | -3.7371E-03 | 2.3755E-04 | -2.6128E-05 | -9.5805E-09 | 2.4634E-06 |
| 11 | -0.36667 | 3.1766E-02 | 4.8717E-03 | -1.8983E-03 | 2.6885E-04 | -3.0586E-06 | -3.4875E-07 | -2.1374E-07 |
| 12 | -3.0073 | -3.9888E-02 | 8.2808E-03 | 1.3779E-04 | -6.6352E-05 | -7.2918E-06 | 1.3143E-06 | -4.455E-08 |
| 13 | 3.6248 | -3.083E-02 | 3.3822E-03 | -2.7186E-04 | 4.6251E-06 | -4.3428E-06 | 8.1026E-07 | -4.2729E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.05 | mm | 0.0162 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.645 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
