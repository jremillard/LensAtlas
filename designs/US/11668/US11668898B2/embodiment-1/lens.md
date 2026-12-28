# Miniature camera lens, 5 elements, 3.17 mm, f/2.46

- lens: US11668898B2/embodiment-1
- source: US11668898B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.17
- f_number: 2.46
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 3.17 mm at f/2.46, with a half field of 41 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.275 | air | stop |
| 2 | 0.868 | 0.419 | 1.544 / 56 | element 1, asphere |
| 3 | 2.128 | 0.108 | air | asphere |
| 4 | -21.307 | 0.2 | 1.705 / 14 | element 2, asphere |
| 5 | -19.545 | 0.102 | air | asphere |
| 6 | infinity | 0.138 | air |  |
| 7 | -6.586 | 0.22 | 1.634 / 23.8 | element 3, asphere |
| 8 | 9.592 | 0.21 | air | asphere |
| 9 | 5.16 | 0.25 | 1.529 / 45.4 | element 4, asphere |
| 10 | 42.915 | 0.486 | air | asphere |
| 11 | 7.549 | 0.531 | 1.559 / 40.4 | element 5, asphere |
| 12 | 1.27 | 0.25 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.184 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -11.109 | 2.0018E+00 | -8.8244E+00 | 3.625E+01 | -9.7452E+01 | 1.4967E+02 | -1.0254E+02 | 0 |
| 3 | 0 | -1.6718E-01 | 2.8126E+00 | -3.5381E+01 | 2.1359E+02 | -7.1881E+02 | 1.2382E+03 | -8.5727E+02 |
| 4 | 0 | -1.1101E-01 | 2.8968E+00 | -2.8597E+01 | 1.8836E+02 | -6.7337E+02 | 1.2466E+03 | -9.2923E+02 |
| 5 | 0 | -2.2434E-01 | 1.6862E+01 | -3.7909E+02 | 5.075E+03 | -4.0702E+04 | 2.0038E+05 | -5.9152E+05 |
| 7 | 0 | -8.353E-01 | 7.2277E+00 | -9.9203E+01 | 8.83E+02 | -4.9711E+03 | 1.7582E+04 | -3.7664E+04 |
| 8 | 0 | -7.583E-01 | 3.2365E+00 | -2.0835E+01 | 9.5683E+01 | -2.9074E+02 | 5.7857E+02 | -7.1023E+02 |
| 9 | 0 | -3.4868E-01 | 8.7522E-02 | -2.8268E-01 | 1.3631E+00 | -1.3934E+01 | 3.9731E+01 | -4.8265E+01 |
| 10 | -78.801 | -2.3926E-01 | 6.4148E-01 | -8.3118E-01 | -1.513E+00 | 5.487E+00 | -6.554E+00 | 3.9513E+00 |
| 11 | 0 | -7.7201E-01 | 1.2813E+00 | -1.354E+00 | 9.5031E-01 | -4.3768E-01 | 1.2991E-01 | -2.39E-02 |
| 12 | -2.6165 | -7.4705E-01 | 1.0525E+00 | -9.7621E-01 | 5.9221E-01 | -2.364E-01 | 6.127E-02 | -9.8812E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 9.5984E+05 | -6.5667E+05 |
| 7 | 4.4456E+04 | -2.2101E+04 |
| 8 | 4.814E+02 | -1.3709E+02 |
| 9 | 2.7365E+01 | -6.039E+00 |
| 10 | -1.2139E+00 | 1.5126E-01 |
| 11 | 2.4798E-03 | -1.1104E-04 |
| 12 | 8.9713E-04 | -3.489E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.17 | mm | 0.0127 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.41 | mm | 0.0193 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 320.08 | mm | 2.56 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.13 | mm | 0.049 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.06 | mm | 0.0885 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.82 | mm | 0.0226 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
