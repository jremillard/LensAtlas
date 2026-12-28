# Miniature camera lens, 4 elements, 3.853 mm, f/2.5

- lens: US8508865B2/table-17
- source: US8508865B2
- example: Table 17, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.853
- f_number: 2.5
- half_field_deg: 30.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Japan R D Center from the patent "Imaging lens". It has
4 elements and 8 aspheric surfaces. The focal length is 3.853 mm at f/2.5, with a half field of
30.25 degrees.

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
- Half field: 30.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.03 | air | stop in the patent, stop |
| 2 | 1.548 | 0.674 | 1.544 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -6.055 | 0.04 | air | 2 in the patent, asphere |
| 4 | 38.941 | 0.302 | 1.64 / 23.4 | 3 in the patent, element 2, asphere |
| 5 | 2.291 | 0.797 | air | 4 in the patent, asphere |
| 6 | -1.594 | 0.445 | 1.544 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.839 | 0.139 | air | 6 in the patent, asphere |
| 8 | 2.917 | 0.419 | 1.544 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.857 | 0.5 | air | 8 in the patent, asphere |
| 10 | infinity | 0.3 | 1.517 / 64.17 | 9 in the patent |
| 11 | infinity | 0.704 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.76636 | 7.9749E-03 | -1.6769E-02 | -4.1295E-02 | -6.3517E-03 | 0 |
| 3 | -175.24 | -5.8214E-02 | -1.3106E-01 | 1.7969E-01 | -8.3389E-02 | 0 |
| 4 | 0 | 7.6879E-02 | -3.1725E-01 | 4.9902E-01 | -1.8295E-01 | 0 |
| 5 | 4.1313 | 2.6875E-02 | -1.1494E-01 | 1.627E-01 | -1.8652E-02 | 0 |
| 6 | -1.0802 | 2.7908E-02 | -1.4132E-01 | 8.7801E-02 | -5.7981E-02 | -1.2891E-02 |
| 7 | -3.8769 | -1.1648E-01 | 2.3367E-02 | -2.8178E-03 | 2.147E-02 | -3.5467E-03 |
| 8 | 0.15755 | -2.1002E-01 | 6.8239E-02 | 5.9684E-03 | -8.1117E-03 | 1.2773E-03 |
| 9 | -6.4516 | -1.2416E-01 | 5.1364E-02 | -1.6675E-02 | 3.4708E-03 | -3.3846E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.853 | mm | 0.0154 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
