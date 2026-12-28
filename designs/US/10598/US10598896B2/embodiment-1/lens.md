# Miniature camera lens, 6 elements, 3.803 mm, f/2.1

- lens: US10598896B2/embodiment-1
- source: US10598896B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.803
- f_number: 2.1
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.803 mm at f/2.1, with a half field of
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
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 1.898 | 0.24 | 1.6355 / 23.97 | 1 in the patent, element 1, asphere |
| 3 | 1.429 | 0.05 | air | 2 in the patent, asphere |
| 4 | 1.635 | 0.628 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -13.637 | 0.594 | air | 4 in the patent, asphere |
| 6 | -5.481 | 0.54 | 1.8211 / 24.06 | 5 in the patent, element 3, asphere |
| 7 | 36.355 | 0.157 | air | 6 in the patent, asphere |
| 8 | -2.486 | 0.489 | 1.713 / 53.94 | 7 in the patent, element 4, asphere |
| 9 | -1.664 | 0.035 | air | 8 in the patent, asphere |
| 10 | 3.492 | 0.553 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -18.555 | 0.724 | air | 10 in the patent, asphere |
| 12 | -2.062 | 0.24 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 5.535 | 0.185 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.0425 | 5.5549E-03 | -3.0037E-02 | -3.286E-02 | 2.5692E-02 | 2.7656E-02 | -6.7422E-02 | 3.4143E-02 |
| 3 | -3.7751 | 1.7671E-02 | -2.5368E-02 | -7.6594E-02 | 8.7452E-02 | -4.8659E-02 | -3.8439E-03 | 1.2293E-02 |
| 4 | -3.6136 | 5.7074E-02 | 1.5471E-02 | -3.7096E-02 | 3.0193E-02 | -1.2679E-04 | 2.8017E-03 | -6.0202E-03 |
| 5 | 0 | -3.9324E-02 | 1.2339E-02 | 1.8242E-02 | -3.0515E-02 | 5.1406E-02 | -1.6213E-02 | -9.5158E-03 |
| 6 | 0 | -1.5836E-01 | 4.3049E-03 | 4.4188E-02 | -7.1146E-02 | 1.4227E-02 | 6.7006E-02 | -4.6207E-02 |
| 7 | 0 | -1.2548E-01 | 4.788E-02 | -1.1671E-02 | 3.6146E-03 | 2.4919E-03 | -1.4707E-03 | 1.1451E-04 |
| 8 | 1.6614 | 5.3357E-02 | -1.0186E-02 | 1.8785E-02 | 1.3051E-03 | -2.1107E-03 | -4.3985E-04 | 3.4384E-04 |
| 9 | -2.7142 | -4.2475E-02 | 1.1179E-02 | 6.5232E-03 | -8.8348E-04 | -1.8274E-05 | 2.4807E-04 | -7.9514E-05 |
| 10 | 0 | -4.1333E-02 | 1.4675E-03 | 6.0333E-04 | -1.2409E-04 | -3.7999E-05 | -2.0028E-06 | -1.2541E-06 |
| 11 | 0 | 9.2393E-03 | -2.3296E-04 | 2.894E-04 | -8.3053E-05 | -3.1349E-05 | -6.8904E-07 | 1.0702E-06 |
| 12 | -4.0281 | -2.3272E-02 | 5.4955E-03 | 3.9077E-04 | -1.19E-04 | -1.3768E-05 | -5.3029E-07 | 7.5351E-07 |
| 13 | 2.0042 | -2.776E-02 | 1.5502E-03 | 1.0525E-04 | -2.2409E-05 | -5.6358E-06 | -1.5137E-07 | 1.1059E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.803 | mm | 0.0152 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.205 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
