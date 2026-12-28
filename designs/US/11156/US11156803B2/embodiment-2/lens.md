# Miniature camera lens, 6 elements, 4.53 mm, f/2.1

- lens: US11156803B2/embodiment-2
- source: US11156803B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.53
- f_number: 2.1
- half_field_deg: 39.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 4.53 mm at f/2.1, with a half field of 39.8 degrees.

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
- Half field: 39.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.392 | air | stop |
| 2 | 1.715 | 0.538 | 1.545 / 56.1 | element 1, asphere |
| 3 | 7.599 | 0.171 | air | asphere |
| 4 | 7.709 | 0.2 | 1.688 / 18.7 | element 2, asphere |
| 5 | 3.383 | 0.245 | air | asphere |
| 6 | infinity | 0.09 | air |  |
| 7 | -188.324 | 0.569 | 1.582 / 30.2 | element 3, asphere |
| 8 | -11.97 | 0.236 | air | asphere |
| 9 | 4.371 | 0.22 | 1.614 / 26 | element 4, asphere |
| 10 | 3.404 | 0.413 | air | asphere |
| 11 | 5.375 | 0.507 | 1.544 / 56 | element 5, asphere |
| 12 | -5.376 | 0.959 | air | asphere |
| 13 | -2.405 | 0.415 | 1.544 / 56 | element 6, asphere |
| 14 | 4.769 | 0.2 | air | asphere |
| 15 | infinity | 0.145 | 1.517 / 64.2 |  |
| 16 | infinity | 0.292 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.9488 | 4.2919E-02 | 4.8449E-02 | -1.2429E-01 | 1.8411E-01 | -1.3111E-01 | 3.8573E-02 | 0 |
| 3 | 45.138 | -3.6948E-02 | -2.5556E-03 | 9.2711E-02 | -1.748E-01 | 1.4321E-01 | -4.6345E-02 | 0 |
| 4 | -12.601 | -7.8017E-02 | 1.7531E-01 | -1.712E-01 | 1.4005E-01 | -8.4358E-02 | 2.1253E-02 | 0 |
| 5 | 3.9295 | -6.5674E-02 | 1.7832E-01 | -1.7129E-01 | 1.651E-01 | -1.1085E-01 | 3.3248E-02 | 0 |
| 7 | 90 | -4.629E-02 | -2.6953E-02 | 8.7908E-02 | -1.0311E-01 | 5.789E-02 | -1.4978E-02 | 0 |
| 8 | 0 | -9.5632E-02 | 2.0864E-03 | 9.2124E-02 | -1.7485E-01 | 1.4675E-01 | -6.4268E-02 | 1.1029E-02 |
| 9 | 4.6061 | -3.0161E-01 | 3.2133E-01 | -4.4965E-01 | 5.946E-01 | -5.3748E-01 | 2.874E-01 | -8.3709E-02 |
| 10 | -15.776 | -2.2248E-01 | 2.1321E-01 | -1.9661E-01 | 1.8418E-01 | -1.2458E-01 | 4.9543E-02 | -1.0251E-02 |
| 11 | -2.6332 | -2.0182E-02 | -6.8401E-02 | 1.0806E-01 | -9.2087E-02 | 5.0429E-02 | -1.8465E-02 | 4.2298E-03 |
| 12 | -24.006 | 1.6962E-02 | -3.8555E-02 | 3.2406E-02 | -7.6102E-03 | -3.104E-03 | 2.2041E-03 | -5.2237E-04 |
| 13 | -0.88282 | -7.9995E-02 | 3.4817E-02 | -1.2891E-03 | -1.8329E-03 | 5.3235E-04 | -7.4732E-05 | 6.0146E-06 |
| 14 | -50.004 | -5.2333E-02 | 1.9074E-02 | -4.8328E-03 | 8.6905E-04 | -1.1966E-04 | 1.2269E-05 | -8.6097E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 1.0219E-02 | 0 |
| 10 | 8.5126E-04 | 0 |
| 11 | -5.3244E-04 | 2.7713E-05 |
| 12 | 5.7498E-05 | -2.4759E-06 |
| 13 | -2.659E-07 | 5.0012E-09 |
| 14 | 3.6784E-08 | -7.2389E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.53 | mm | 0.0181 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.94 | mm | 0.0315 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.93 | mm | 0.0714 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 21.92 | mm | 0.175 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -27.45 | mm | 0.22 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.02 | mm | 0.0402 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.88 | mm | 0.023 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
