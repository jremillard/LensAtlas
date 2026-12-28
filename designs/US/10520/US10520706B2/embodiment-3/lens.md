# Miniature camera lens, 6 elements, 3.775 mm, f/2.1

- lens: US10520706B2/embodiment-3
- source: US10520706B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.775
- f_number: 2.1
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.775 mm at f/2.1, with a half field of
38.2 degrees.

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
- Half field: 38.205 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | stop in the patent, stop |
| 2 | 2.3687 | 0.23 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.7523 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.6436 | 0.577 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -14.3534 | 0.595 | air | 4 in the patent, asphere |
| 6 | -57.3986 | 0.268 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 9.9305 | 0.277 | air | 6 in the patent, asphere |
| 8 | -2.4361 | 0.634 | 1.5449 / 55.93 | 7 in the patent, element 4, asphere |
| 9 | -1.8221 | 0.03 | air | 8 in the patent, asphere |
| 10 | 6.7188 | 0.471 | 1.8515 / 40.78 | 9 in the patent, element 5, asphere |
| 11 | -11.1094 | 0.672 | air | 10 in the patent, asphere |
| 12 | -1.8669 | 0.23 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 4.4328 | 0.147 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.2209 | -6.0564E-02 | -8.0355E-03 | -6.3713E-03 | -9.5968E-02 | 2.4203E-01 | -2.4173E-01 | 9.0441E-02 |
| 3 | -6.8027 | -1.6513E-02 | 3.4889E-02 | -2.4552E-01 | 3.8468E-01 | -3.4784E-01 | 1.6781E-01 | -2.8525E-02 |
| 4 | -6.6588 | 1.0055E-01 | 2.739E-02 | -1.1937E-01 | 1.6125E-01 | -7.6793E-02 | -9.8251E-03 | 1.5587E-02 |
| 5 | -65.511 | -2.8449E-02 | 3.1646E-03 | 9.8966E-02 | -1.989E-01 | 3.0153E-01 | -2.5858E-01 | 8.5266E-02 |
| 6 | 98.44 | -1.9815E-01 | -6.1341E-03 | 7.6755E-02 | -4.4021E-02 | -1.5555E-02 | 5.5471E-02 | -3.5352E-02 |
| 7 | -8.0045 | -1.3673E-01 | 1.0914E-02 | 1.7541E-02 | 4.9382E-03 | 2.5798E-03 | -4.9395E-03 | 1.2057E-03 |
| 8 | 2.8932 | 1.1514E-01 | -6.712E-02 | 1.316E-02 | 6.9037E-03 | -2.8023E-03 | -3.2591E-03 | 3.0703E-03 |
| 9 | -4.3397 | -7.4304E-02 | 2.5494E-02 | -5.155E-03 | -2.5693E-03 | -8.683E-04 | 6.9639E-05 | 3.1673E-04 |
| 10 | 3.8141 | -4.6988E-02 | 5.3486E-03 | -3.8777E-03 | -7.9497E-04 | 1.9857E-04 | 9.2926E-05 | -1.1785E-05 |
| 11 | 22.554 | 2.498E-03 | -1.0797E-02 | 1.826E-04 | 2.1347E-04 | 3.0025E-05 | 4.7673E-06 | 1.4898E-07 |
| 12 | -4.9743 | -6.375E-02 | 7.8884E-03 | 1.4585E-03 | -5.1302E-05 | -2.7858E-05 | -3.6792E-06 | 1.0363E-06 |
| 13 | -1.7924 | -5.9927E-02 | 1.3221E-02 | -1.5702E-03 | 1.4339E-05 | 6.9497E-06 | 5.0547E-07 | -1.0736E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.775 | mm | 0.0151 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.205 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
