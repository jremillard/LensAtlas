# Wide-angle lens, 6 elements, 1.96 mm, f/2.43

- lens: US10649179B2/embodiment-6
- source: US10649179B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.96
- f_number: 2.43
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.96 mm at f/2.43, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.537 | 0.29 | 1.545 / 56.1 | element 1, asphere |
| 2 | 3.922 | 0.38 | air | asphere |
| 3 | infinity | -0.094 | air |  |
| 4 | 1.095 | 0.294 | 1.614 / 26 | element 2, asphere |
| 5 | 1.056 | 0.22 | air | asphere |
| 6 | infinity | 0.018 | air | stop |
| 7 | 7.942 | 0.423 | 1.545 / 56.1 | element 3, asphere |
| 8 | -2.347 | -0.01 | air | asphere |
| 9 | infinity | 0.097 | air |  |
| 10 | 1.576 | 0.564 | 1.545 / 56.1 | element 4, asphere |
| 11 | -1.362 | 0.127 | air | asphere |
| 12 | -0.733 | 0.27 | 1.614 / 26 | element 5, asphere |
| 13 | -2.366 | 0.249 | air | asphere |
| 14 | 1.439 | 1.059 | 1.544 / 56 | element 6, asphere |
| 15 | 1.658 | 0.35 | air | asphere |
| 16 | infinity | 0.11 | 1.517 / 64.2 |  |
| 17 | infinity | 0.433 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -90 | 3.9518E-01 | -4.3867E-01 | 3.5136E-01 | -1.7611E-01 | 4.9188E-02 | -5.7757E-03 | 0 |
| 2 | -90 | 1.3264E+00 | -2.4654E+00 | 4.4646E+00 | -4.7534E+00 | 2.4832E+00 | -4.4657E-01 | 0 |
| 4 | 0 | 1.1274E-02 | -1.1371E+00 | 3.5494E+00 | -9.5389E+00 | 1.1237E+01 | -4.5597E+00 | 0 |
| 5 | -2.0997 | 2.6341E-01 | -1.7414E+00 | 1.3351E+01 | -5.0238E+01 | 7.8496E+01 | 0 | 0 |
| 7 | -4.1434 | -2.2861E-01 | -1.291E+00 | 6.6395E+00 | -2.4178E+01 | 2.2674E+01 | 0 | 0 |
| 8 | -0.094913 | -1.6234E+00 | 5.3124E+00 | -1.7149E+01 | 3.2222E+01 | -3.1217E+01 | 0 | 0 |
| 10 | -26.058 | -5.4293E-01 | 1.3935E+00 | -1.9404E+00 | 2.6706E+00 | -2.922E+00 | 4.5367E-01 | 0 |
| 11 | -14.812 | -9.1383E-01 | 2.9724E-01 | 7.7542E+00 | -2.6422E+01 | 3.5425E+01 | -1.8121E+01 | 0 |
| 12 | -2.2063 | -1.7661E-01 | 1.3579E+00 | 1.4133E+00 | -1.5796E+01 | 2.5244E+01 | -1.2712E+01 | 0 |
| 13 | -1.4343 | -1.8693E-01 | 2.706E+00 | -6.374E+00 | 7.3285E+00 | -4.5671E+00 | 1.4966E+00 | -2.0363E-01 |
| 14 | -18.167 | -1.5004E-01 | 9.7392E-02 | -5.0415E-02 | 2.9829E-02 | -2.3214E-02 | 9.2054E-03 | -1.2223E-03 |
| 15 | -8.1466 | -8.0039E-02 | 4.7279E-02 | -3.5296E-02 | 1.8474E-02 | -6.0693E-03 | 1.0922E-03 | -8.3492E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.96 | mm | 0.00784 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.78 | mm | 0.0222 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 25.86 | mm | 0.207 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.37 | mm | 0.027 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.44 | mm | 0.0115 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.85 | mm | 0.0148 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 7.41 | mm | 0.0593 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
