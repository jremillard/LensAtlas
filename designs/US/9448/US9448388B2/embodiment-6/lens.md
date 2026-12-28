# Wide-angle lens, 5 elements, 3.06 mm, f/2

- lens: US9448388B2/embodiment-6
- source: US9448388B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.06
- f_number: 2
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.06 mm at f/2,
with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.50904 | 0.796742 | 1.514 / 56.8 | element 1, asphere |
| 2 | 1.59356 | 4.172675 | air | asphere |
| 3 | infinity | -0.36597 | air | stop |
| 4 | 2.36495 | 0.703695 | 1.565 / 58 | element 2, asphere |
| 5 | -9.20538 | 0.766828 | air | asphere |
| 6 | -3.96665 | 0.773956 | 1.565 / 58 | element 3, asphere |
| 7 | -3.3475 | 0.128823 | air | asphere |
| 8 | -19.1128 | 1.193613 | 1.565 / 58 | element 4, asphere |
| 9 | -2.11807 | 0.384924 | air | asphere |
| 10 | -1.36773 | 0.49381 | 1.65 / 21.4 | element 5, asphere |
| 11 | -3.02608 | 0.1 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 1.623541 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.364446 | 3.03151E-03 | 3.11535E-04 | 6.03641E-06 | -1.90703E-05 | 1.68207E-06 | -4.4284E-08 |
| 2 | -0.797073 | 2.47474E-02 | 1.09227E-03 | 2.11777E-03 | -1.38673E-04 | -2.43097E-05 | 5.42793E-07 |
| 4 | -0.976489 | 1.19749E-02 | 3.29173E-03 | -1.41246E-03 | 2.09487E-03 | -1.07114E-03 | 4.80842E-05 |
| 5 | 45.184506 | 1.53107E-02 | -8.8675E-03 | 1.637E-02 | -9.72154E-03 | 1.55553E-03 | 4.47459E-04 |
| 6 | -4.955335 | -3.15766E-02 | -7.36452E-03 | 9.93051E-03 | -1.85429E-02 | 8.34169E-03 | -9.07537E-04 |
| 7 | -4.26661 | -2.02516E-02 | -1.45844E-02 | 1.47638E-02 | -8.52821E-03 | -3.64995E-05 | 8.24445E-04 |
| 8 | -17.215386 | -2.8108E-02 | 1.26828E-02 | -2.57367E-02 | 1.81999E-02 | -8.19803E-03 | 1.22153E-03 |
| 9 | 0.01572 | 1.04073E-02 | 4.37395E-04 | -8.83115E-04 | -2.21655E-04 | -4.19162E-05 | 5.89942E-06 |
| 10 | -0.56999 | 2.87988E-02 | -1.68233E-04 | -1.52077E-04 | 2.58158E-05 | -6.96422E-06 | 1.05801E-05 |
| 11 | -1.957095 | 4.7895E-03 | -4.65598E-04 | 1.47492E-04 | -1.37919E-05 | 1.27305E-06 | -1.66946E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.06009 | mm | 0.0122 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.5946 | mm | 0.0528 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.39442 | mm | 0.0272 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 26.056 | mm | 0.208 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.09863 | mm | 0.0328 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.31667 | mm | 0.0345 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 50 deg | 3.74 | mm | 0.0748 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, stop.
