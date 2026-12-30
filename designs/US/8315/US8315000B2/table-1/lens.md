# Miniature camera lens, 4 elements, 4.8 mm, f/2.47

- lens: US8315000B2/table-1
- source: US8315000B2
- example: TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.8
- f_number: 2.47
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length
is 4.8 mm at f/2.47.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.47 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.57.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 6.709 | 1.18 | 1.58913 / 61.3 | element 1, asphere |
| 3 | -2.720 | 0.1 | air | asphere |
| 4 | 5.918 | 0.6 | 1.80543 / 26.1 | element 2, asphere |
| 5 | 2.209 | 0.82 | air | asphere |
| 6 | -5.092 | 1.33 | 1.53175 / 56.0 | element 3, asphere |
| 7 | -1.406 | 0.1 | air | asphere |
| 8 | 4.022 | 0.84 | 1.53175 / 56.0 | element 4, asphere |
| 9 | 1.233 | 1 | air | asphere |
| 10 | infinity | 0.1 | 1.51630 / 64.1 | filter or cover glass |
| 11 | infinity | 0.72 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 4.55767 | -2.6088E-02 | -4.84268E-03 | -4.29967E-03 | 1.0672E-03 | 0 |
| 3 | 1.0006 | -9.8811E-05 | 4.46523E-03 | -3.09313E-03 | 4.81011E-04 | 0 |
| 4 | -1.40836 | -2.97755E-02 | 1.45993E-02 | -1.77521E-03 | 7.829E-06 | 0 |
| 5 | -3.01554 | -9.65458E-03 | 6.11979E-03 | 4.32172E-04 | -2.19381E-04 | 0 |
| 6 | -3.02381 | 3.19368E-02 | -1.12073E-02 | 2.04566E-03 | -7.52E-07 | 0 |
| 7 | -3.81636 | -2.19406E-02 | 4.27939E-03 | -4.96682E-04 | -1.9336E-05 | 2.4484E-05 |
| 8 | -2.90692 | -4.59317E-02 | 6.02061E-03 | -7.49311E-04 | 9.9091E-05 | -8.211E-06 |
| 9 | -4.79783 | -2.64088E-02 | 3.90884E-03 | -5.58339E-04 | 4.7373E-05 | -1.93E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.8 | mm | 0.0533 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
