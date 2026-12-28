# Miniature camera lens, 6 elements, 4.65 mm, f/2.23

- lens: US9279960B2/embodiment-9
- source: US9279960B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.65
- f_number: 2.23
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile terminal". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.65 mm at f/2.23, with a half field of 35.9 degrees.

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
- Half field: 35.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.351 | air | stop |
| 2 | 1.758 | 0.642 | 1.544 / 55.9 | element 1, asphere |
| 3 | 78.128 | 0.092 | air | asphere |
| 4 | 5.186 | 0.24 | 1.65 / 21.5 | element 2, asphere |
| 5 | 2.209 | 0.786 | air | asphere |
| 6 | 7.805 | 0.258 | 1.65 / 21.5 | element 3, asphere |
| 7 | 7.065 | 0.374 | air | asphere |
| 8 | -10.356 | 0.503 | 1.544 / 55.9 | element 4, asphere |
| 9 | -25.176 | 0.04 | air | asphere |
| 10 | -13.109 | 0.352 | 1.544 / 55.9 | element 5, asphere |
| 11 | -22.599 | 0.04 | air | asphere |
| 12 | 1.812 | 1.239 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.784 | 0.6 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.237 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.5582 | -7.6163E-03 | -3.0508E-04 | -8.4381E-03 | 1.0013E-02 | -6.2738E-03 | 1.1113E-03 | 7.4757E-05 |
| 3 | -1 | -6.207E-04 | 4.0563E-02 | -5.3275E-02 | 3.5826E-02 | -1.003E-03 | -1.3319E-02 | 5.033E-03 |
| 4 | -5.0601 | -5.7505E-02 | 9.5049E-02 | -8.8713E-02 | 5.087E-02 | -1.7958E-02 | 5.3502E-03 | -2.8352E-03 |
| 5 | -5.8896 | 1.3038E-02 | 7.2119E-02 | -8.2578E-02 | 9.5037E-02 | -5.4161E-02 | 7.947E-03 | 6.0702E-03 |
| 6 | 3 | -7.1032E-02 | -3.4853E-02 | 4.1022E-02 | -1.9148E-02 | -1.4833E-02 | 2.0969E-02 | -5.8652E-03 |
| 7 | -61.937 | -4.2683E-02 | -5.7453E-02 | 7.0327E-02 | -4.2431E-02 | 7.3507E-03 | 4.8288E-03 | -1.5688E-03 |
| 8 | 2.9728 | -1.2998E-01 | 6.0568E-02 | -1.006E-02 | 2.5186E-03 | -4.9514E-04 | -2.1167E-04 | 4.563E-05 |
| 9 | -20 | -3.6244E-01 | 3.6706E-01 | -2.8969E-01 | 1.5777E-01 | -4.9719E-02 | 8.1587E-03 | -5.4746E-04 |
| 10 | 2.8064 | 1.3678E-01 | -8.8403E-02 | 6.6513E-03 | 7.2116E-03 | -2.3068E-03 | 2.7883E-04 | -1.2696E-05 |
| 11 | -0.45964 | 2.008E-01 | -1.5224E-01 | 5.1654E-02 | -9.0705E-03 | 6.8661E-04 | 3.5484E-07 | -1.8736E-06 |
| 12 | -2.244 | -2.0169E-01 | 8.8776E-02 | -1.9452E-02 | 2.1922E-03 | -1.1071E-04 | 6.5573E-07 | 9.11E-08 |
| 13 | -3.5442 | -6.2179E-02 | 1.4641E-02 | -2.5981E-03 | 3.8903E-04 | -4.2574E-05 | 2.64E-06 | -6.7139E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.65 | mm | 0.0186 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.3 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.11 | mm | 0.0489 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -132.74 | mm | 1.06 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -32.72 | mm | 0.262 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -58.13 | mm | 0.465 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 14.97 | mm | 0.12 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
