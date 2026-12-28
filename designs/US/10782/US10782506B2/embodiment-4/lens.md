# Wide-angle lens, 6 elements, 1.15 mm, f/2.05

- lens: US10782506B2/embodiment-4
- source: US10782506B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.15
- f_number: 2.05
- half_field_deg: 94
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 1.15 mm at f/2.05, with a half field of 94 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 94.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.243 | 0.5 | 1.61 / 57.9 | element 1, asphere |
| 2 | 1.224 | 0.957 | air | asphere |
| 3 | -1.746 | 0.973 | 1.853 / 39 | element 2, asphere |
| 4 | -2.475 | 0.174 | air | asphere |
| 5 | 1.323 | 0.403 | 1.518 / 63.5 | element 3, asphere |
| 6 | -2.746 | -0.035 | air | asphere |
| 7 | infinity | 0.498 | air | stop |
| 8 | -16.531 | 0.595 | 1.544 / 56 | element 4, asphere |
| 9 | -0.811 | 0.104 | air | asphere |
| 10 | -0.361 | 0.22 | 1.669 / 19.5 | element 5, asphere |
| 11 | -0.824 | 0.08 | air | asphere |
| 12 | 0.626 | 0.318 | 1.56 / 40 | element 6, asphere |
| 13 | 0.962 | 0.3 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.403 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -17.903 | 2.207E-04 | 1.1122E-03 | -1.3032E-04 | -5.3186E-06 | 0 |
| 2 | -0.80072 | -6.7759E-02 | 7.7609E-02 | -5.7811E-02 | 2.7983E-02 | 0 |
| 3 | -2.3869 | -5.284E-02 | 1.0984E-01 | -4.8038E-02 | 4.5727E-03 | 0 |
| 4 | 3.789 | 9.6339E-02 | 1.5349E-01 | -1.1533E-01 | 1.8457E-01 | 0 |
| 5 | 1.6941 | -1.4435E-01 | 1.1122E-02 | -3.1924E-01 | 0 | 0 |
| 6 | -19.349 | -2.6698E-01 | 2.1004E-01 | -3.3392E-02 | 0 | 0 |
| 8 | 81.974 | -3.7429E-01 | 8.7898E-01 | -5.2246E+00 | 6.8071E+00 | 0 |
| 9 | -1.2948 | -1.0711E-01 | -8.7749E-01 | 2.0823E-01 | 2.7177E+00 | -1.5365E+00 |
| 10 | -2.9193 | -5.0771E-01 | 1.1272E+00 | -3.1957E+00 | 8.6898E+00 | -7.5925E+00 |
| 11 | -2.5527 | 4.0303E-01 | -9.076E-01 | 2.2854E+00 | -2.2005E+00 | 6.6038E-01 |
| 12 | -5.3659 | -1.7086E-01 | -5.2219E-01 | 7.6208E-01 | -3.7239E-01 | 6.511E-02 |
| 13 | -0.98612 | -6.3835E-01 | 2.9678E-01 | -8.9063E-02 | -3.9488E-03 | 1.0841E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.15 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.55 | mm | 0.0284 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.99 | mm | 0.144 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.79 | mm | 0.0143 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.55 | mm | 0.0124 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.19 | mm | 0.00952 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.39 | mm | 0.0191 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
