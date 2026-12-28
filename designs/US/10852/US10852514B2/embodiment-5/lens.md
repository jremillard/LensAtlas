# Miniature camera lens, 5 elements, 3.6 mm, f/2.1

- lens: US10852514B2/embodiment-5
- source: US10852514B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.6
- f_number: 2.1
- half_field_deg: 41.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.6 mm at f/2.1, with a half field of 41.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.309 | air | stop |
| 2 | 1.36 | 0.576 | 1.545 / 56.1 | element 1, asphere |
| 3 | 5.195 | 0.058 | air | asphere |
| 4 | 7.325 | 0.21 | 1.669 / 19.4 | element 2, asphere |
| 5 | 3.208 | 0.165 | air | asphere |
| 6 | infinity | 0.159 | air |  |
| 7 | -17.131 | 0.406 | 1.544 / 56 | element 3, asphere |
| 8 | -11.488 | 0.409 | air | asphere |
| 9 | -15.5 | 0.447 | 1.544 / 56 | element 4, asphere |
| 10 | -1.95 | 0.919 | air | asphere |
| 11 | -1.227 | 0.34 | 1.534 / 55.9 | element 5, asphere |
| 12 | -32.2 | 0.2 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.191 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -8.1643 | 4.0282E-01 | -6.2358E-01 | 1.2207E+00 | -1.7732E+00 | 1.5289E+00 | -5.7411E-01 | 0 |
| 3 | 0 | -2.396E-01 | 4.6456E-01 | -4.0805E-01 | -2.3214E-01 | 9.3163E-01 | -6.9839E-01 | 0 |
| 4 | -25.208 | -2.4471E-01 | 5.5533E-01 | 1.6362E-01 | -2.2338E+00 | 3.6628E+00 | -2.0613E+00 | 0 |
| 5 | 3.3421 | -2.886E-03 | -6.0802E-01 | 6.8511E+00 | -2.7005E+01 | 5.5878E+01 | -5.8672E+01 | 2.4715E+01 |
| 7 | 0 | -1.9702E-01 | -4.3053E-02 | 6.8988E-01 | -2.9957E+00 | 5.3374E+00 | -4.6073E+00 | 1.5995E+00 |
| 8 | -88.545 | -2.5329E-01 | 5.1395E-01 | -1.8461E+00 | 3.6388E+00 | -4.1126E+00 | 2.383E+00 | -5.2912E-01 |
| 9 | 0 | -1.7896E-01 | 3.332E-01 | -9.7598E-01 | 1.7276E+00 | -1.9776E+00 | 1.4457E+00 | -6.4502E-01 |
| 10 | -7.3855 | -1.5586E-01 | 8.0776E-02 | 5.461E-02 | -2.4861E-01 | 3.3372E-01 | -2.1827E-01 | 7.5699E-02 |
| 11 | -1 | -3.4525E-02 | 8.1142E-02 | -5.4632E-02 | 2.9207E-02 | -1.0392E-02 | 2.2782E-03 | -2.9715E-04 |
| 12 | 0 | -3.9064E-02 | 1.5768E-02 | -4.7892E-03 | 7.2451E-04 | -8.8806E-05 | 1.7676E-05 | -2.6319E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 1.5969E-01 | -1.6762E-02 |
| 10 | -1.3435E-02 | 9.6287E-04 |
| 11 | 2.1225E-05 | -6.4073E-07 |
| 12 | 1.9469E-07 | -5.8269E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.21 | mm | 0.0257 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.71 | mm | 0.0697 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 62.52 | mm | 0.5 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.05 | mm | 0.0324 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.4 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
