# Zoom lens, 12 elements, 12.32 to 23.9 mm, f/5.15 to 6.71

- lens: US12809137B2/example-15
- source: US12809137B2
- example: Example 15, TABLE-US-00043 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.32 to 23.9
- f_number: 5.15 to 6.71
- half_field_deg: 54.2 to 31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 12 elements and 7 aspheric surfaces. The focal length is 12.32 to 23.9 mm
at f/5.15 to 6.71, with a half field of 54.2 to 31 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d17 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 12.32 | 5.15 | 54.2 | 18.7 | 1.42 | 8 | 11.01 |
| 2 | 17.42 | 5.78 | 40.7 | 8.48 | 1.17 | 11.09 | 13.15 |
| 3 | 23.9 | 6.71 | 31 | 2.32 | 1.64 | 11.4 | 18.77 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.0103 | 1 | 1.48749 / 70.24 | element 1 |
| 2 | 12.5109 | 4.792 | air |  |
| 3 | 73.9593 | 1.3596 | 1.53409 / 55.87 | element 2, asphere |
| 4 | 10.7314 | 5.808 | air | asphere |
| 5 | 23.8312 | 3.1314 | 1.66121 / 20.35 | element 3, asphere |
| 6 | 58.912 | d6 | air | asphere |
| 7 | infinity | 0.7 | air | stop |
| 8 | -155.8595 | 2.7969 | 1.53409 / 55.87 | element 4, asphere |
| 9 | -17.0033 | 5.7694 | air | asphere |
| 10 | 816.0146 | 2.5099 | 1.43875 / 94.66 | element 5 |
| 11 | -10.1445 | 0.45 | 1.72916 / 54.68 | element 6 |
| 12 | 31.271 | 0.05 | air |  |
| 13 | 10.5952 | 3.9759 | 1.48749 / 70.24 | element 7 |
| 14 | -20.3428 | 2.0656 | air |  |
| 15 | 63.8046 | 5.7597 | 1.60311 / 60.64 | element 8 |
| 16 | -6.6391 | 0.5 | 1.883 / 39.22 | element 9 |
| 17 | -14.964 | d17 | air | asphere |
| 18 | 24.4068 | 0.5486 | 1.755 / 52.32 | element 10 |
| 19 | 15.6287 | d19 | air |  |
| 20 | -28.5535 | 3.9999 | 1.95906 / 17.47 | element 11 |
| 21 | -16.4197 | 1.01 | 1.883 / 39.22 | element 12 |
| 22 | -121.0649 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 6.2841854E-05 | -8.8224365E-08 | 1.4707419E-09 | 0 |
| 4 | 0 | -7.3787961E-05 | 7.2201427E-08 | -1.8400991E-09 | 1.5314617E-11 |
| 5 | 0 | -1.3794522E-04 | -6.4957653E-07 | -6.472746E-10 | -3.9113094E-11 |
| 6 | 0 | -1.2667846E-04 | -5.5173294E-07 | -3.3088719E-09 | 5.6679484E-12 |
| 8 | 0 | -9.6088192E-05 | -2.2402146E-07 | 7.5748695E-08 | -2.0123997E-09 |
| 9 | 0 | -3.287239E-05 | -6.8967354E-07 | 1.5022311E-07 | -5.0288045E-09 |
| 17 | 0 | 6.2296419E-05 | 5.5167392E-07 | -4.9347515E-09 | 1.9541E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.32 | mm | 0.0493 | printed | TABLE-US-00043 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.01 | mm | 0.044 | printed | TABLE-US-00043 or the text next to it |
| f_2 | focal length | position 2 | 17.42 | mm | 0.0697 | printed | TABLE-US-00043 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.15 | mm | 0.0526 | printed | TABLE-US-00043 or the text next to it |
| f_3 | focal length | position 3 | 23.9 | mm | 0.0956 | printed | TABLE-US-00043 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 18.77 | mm | 0.0751 | printed | TABLE-US-00043 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
