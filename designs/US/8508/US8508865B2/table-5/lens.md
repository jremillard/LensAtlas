# Miniature camera lens, 4 elements, 3.548 mm, f/2.4

- lens: US8508865B2/table-5
- source: US8508865B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.548
- f_number: 2.4
- half_field_deg: 32.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Japan R D Center from the patent "Imaging lens". It has
4 elements and 8 aspheric surfaces. The focal length is 3.548 mm at f/2.4, with a half field of
32.35 degrees.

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
- Half field: 32.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 1.622 | 0.657 | 1.544 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -5.899 | 0.06 | air | 2 in the patent, asphere |
| 4 | 42.323 | 0.33 | 1.64 / 23.4 | 3 in the patent, element 2, asphere |
| 5 | 2.351 | 0.75 | air | 4 in the patent, asphere |
| 6 | -2.312 | 0.605 | 1.544 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.847 | 0.099 | air | 6 in the patent, asphere |
| 8 | 3.569 | 0.406 | 1.544 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.858 | 0.5 | air | 8 in the patent, asphere |
| 10 | infinity | 0.3 | 1.517 / 64.17 | 9 in the patent |
| 11 | infinity | 0.601 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.8613 | 2.8158E-03 | -4.3287E-04 | -3.2208E-02 | -1.3428E-02 | 0 |
| 3 | -204.23 | -5.1127E-02 | -1.1561E-01 | 1.9288E-01 | -7.1225E-02 | 0 |
| 4 | 0 | 8.2588E-02 | -3.1616E-01 | 5.0718E-01 | -1.7875E-01 | 0 |
| 5 | 4.5761 | 2.6619E-02 | -1.3618E-01 | 1.6316E-01 | -4.2345E-02 | 0 |
| 6 | -1.0772 | 2.315E-02 | -1.2204E-01 | 1.1094E-01 | -7.5557E-02 | 2.5327E-02 |
| 7 | -3.9563 | -1.2785E-01 | 3.0552E-02 | -4.5331E-03 | 1.9723E-02 | -4.9585E-03 |
| 8 | 0.55583 | -2.0862E-01 | 6.7544E-02 | 5.9718E-03 | -8.0847E-03 | 1.2461E-03 |
| 9 | -6.1695 | -1.2704E-01 | 5.1197E-02 | -1.6854E-02 | 3.4207E-03 | -3.4154E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.548 | mm | 0.0142 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
