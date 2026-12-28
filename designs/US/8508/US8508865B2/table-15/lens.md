# Miniature camera lens, 4 elements, 3.528 mm, f/2.4

- lens: US8508865B2/table-15
- source: US8508865B2
- example: Table 15, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.528
- f_number: 2.4
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Japan R D Center from the patent "Imaging lens". It has
4 elements and 8 aspheric surfaces. The focal length is 3.528 mm at f/2.4, with a half field of 32.5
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
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 1.656 | 0.579 | 1.544 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -6.463 | 0.059 | air | 2 in the patent, asphere |
| 4 | 26.958 | 0.329 | 1.64 / 23.4 | 3 in the patent, element 2, asphere |
| 5 | 2.451 | 0.82 | air | 4 in the patent, asphere |
| 6 | -2.532 | 0.617 | 1.544 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.858 | 0.084 | air | 6 in the patent, asphere |
| 8 | 3.366 | 0.386 | 1.544 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.851 | 0.5 | air | 8 in the patent, asphere |
| 10 | infinity | 0.3 | 1.517 / 64.17 | 9 in the patent |
| 11 | infinity | 0.641 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.93193 | 4.7424E-04 | -8.7026E-03 | -3.4025E-02 | -1.4447E-02 | 0 |
| 3 | -247.08 | -4.6403E-02 | -1.2136E-01 | 1.8438E-01 | -7.5827E-02 | 0 |
| 4 | 0 | 8.4363E-02 | -3.1733E-01 | 5.0411E-01 | -1.8449E-01 | 0 |
| 5 | 4.7195 | 2.9598E-02 | -1.4043E-01 | 1.5992E-01 | -3.9558E-02 | 0 |
| 6 | -0.85414 | 2.1107E-02 | -1.2331E-01 | 1.1483E-01 | -7.3989E-02 | 2.6098E-02 |
| 7 | -4.0378 | -1.272E-01 | 3.1153E-02 | -4.227E-03 | 2.0204E-02 | -4.762E-03 |
| 8 | 0.52724 | -2.0866E-01 | 6.7532E-02 | 5.9754E-03 | -8.0801E-03 | 1.2502E-03 |
| 9 | -5.9896 | -1.266E-01 | 5.1414E-02 | -1.6818E-02 | 3.4291E-03 | -3.3886E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.528 | mm | 0.0141 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
