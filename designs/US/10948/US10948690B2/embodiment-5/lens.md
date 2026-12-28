# Miniature camera lens, 5 elements, 6.88 mm, f/2.7

- lens: US10948690B2/embodiment-5
- source: US10948690B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.88
- f_number: 2.7
- half_field_deg: 20.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 6.88 mm at f/2.7, with a half field of 20.5 degrees.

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
- Half field: 20.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.525 | air | stop |
| 2 | 1.653 | 1.014 | 1.534 / 55.9 | element 1, asphere |
| 3 | -2.43 | 0.049 | air | asphere |
| 4 | -2.111 | 0.582 | 1.671 / 19.3 | element 2, asphere |
| 5 | -2.378 | 0.054 | air | asphere |
| 6 | -2.829 | 0.2 | 1.555 / 45.2 | element 3, asphere |
| 7 | 2.42 | 0.102 | air | asphere |
| 8 | infinity | 0.21 | air |  |
| 9 | 2.489 | 0.2 | 1.544 / 56 | element 4, asphere |
| 10 | 2.09 | 2.313 | air | asphere |
| 11 | -3.115 | 0.626 | 1.544 / 56 | element 5, asphere |
| 12 | -7.26 | 0.3 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.141 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.31237 | 7.8795E-04 | 1.0928E-02 | -2.4341E-02 | 2.4415E-02 | -1.4053E-02 | 3.3155E-03 | -4.4638E-04 |
| 3 | -9.3145 | 1.6224E-01 | -4.1044E-01 | 6.8126E-01 | -6.6467E-01 | 3.5886E-01 | -9.7094E-02 | 9.552E-03 |
| 4 | -1.9318 | 2.6946E-01 | -5.3959E-01 | 8.8886E-01 | -8.8329E-01 | 4.9024E-01 | -1.3396E-01 | 1.2455E-02 |
| 5 | 2.4745 | 4.4569E-01 | -1.099E+00 | 2.5266E+00 | -3.3733E+00 | 2.6153E+00 | -1.1014E+00 | 2.0593E-01 |
| 6 | 4.3119 | 2.1566E-01 | -5.7117E-01 | 1.9135E+00 | -3.1538E+00 | 2.9315E+00 | -1.4824E+00 | 3.4829E-01 |
| 7 | -39.409 | -1.3205E-01 | 2.8075E-01 | -2.6649E-01 | -1.7721E-01 | 5.351E-01 | -4.1897E-01 | 1.2482E-01 |
| 9 | -67.604 | -9.0833E-02 | -1.4135E+00 | 4.5364E+00 | -9.0714E+00 | 1.0955E+01 | -7.4101E+00 | 2.1105E+00 |
| 10 | -28.386 | 2.4297E-02 | -7.0081E-01 | 1.9131E+00 | -2.9081E+00 | 2.7737E+00 | -1.4857E+00 | 3.3777E-01 |
| 11 | -12.827 | -1.3738E-01 | 1.9442E-01 | -2.2968E-01 | 1.7356E-01 | -8.3729E-02 | 2.592E-02 | -5.0099E-03 |
| 12 | -65.608 | -2.2655E-01 | 2.9188E-01 | -2.7649E-01 | 1.6632E-01 | -6.4706E-02 | 1.6307E-02 | -2.5751E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 5.5321E-04 | -2.6719E-05 |
| 12 | 2.312E-04 | -8.9577E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.88 | mm | 0.0275 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.02 | mm | 0.0162 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -222.92 | mm | 1.78 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.32 | mm | 0.0186 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -29.11 | mm | 0.233 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.59 | mm | 0.0847 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -224.701): the patent means something else, or the
  number is misprinted.
