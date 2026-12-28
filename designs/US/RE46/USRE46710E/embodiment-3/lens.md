# Miniature camera lens, 7 elements, 3.24 mm, f/2.2

- lens: USRE46710E/embodiment-3
- source: USRE46710E
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.24
- f_number: 2.2
- half_field_deg: 42.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly system".
It has 7 elements and 14 aspheric surfaces. The focal length is 3.24 mm at f/2.2, with a half field
of 42.4 degrees.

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
- Half field: 42.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.89468 | 0.338 | 1.64 / 23.3 | element 1, asphere |
| 2 | 2.55993 | 0.216 | air | asphere |
| 3 | infinity | -0.102 | air | stop |
| 4 | 1.98576 | 0.411 | 1.544 / 55.9 | element 2, asphere |
| 5 | 29.3376 | 0.11 | air | asphere |
| 6 | 4.4094 | 0.24 | 1.65 / 21.4 | element 3, asphere |
| 7 | 2.84375 | 0.217 | air | asphere |
| 8 | -35.3832 | 0.476 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.71894 | 0.287 | air | asphere |
| 10 | -0.8143 | 0.283 | 1.65 / 21.4 | element 5, asphere |
| 11 | -1.29136 | 0.03 | air | asphere |
| 12 | 2.90041 | 0.671 | 1.544 / 55.9 | element 6, asphere |
| 13 | -1.33594 | 0.175 | air | asphere |
| 14 | infinity | 0.481 | 1.535 / 56.3 | element 7, asphere |
| 15 | 0.96467 | 0.6 | air | asphere |
| 16 | infinity | 0.2 | 1.516 / 64.1 |  |
| 17 | infinity | 0.342 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.4462 | -1.56694E-02 | 8.62105E-04 | -1.7187E-02 | 6.2047E-03 | 3.54602E-03 | 0 |
| 2 | -10.3793 | -5.41895E-02 | 3.05195E-02 | -5.97881E-02 | 7.85564E-02 | -1.47308E-10 | 0 |
| 4 | -5.08519 | -2.8541E-02 | 2.29569E-01 | -6.68341E-01 | 6.32519E-01 | 9.49563E-01 | -1.4763E+00 |
| 5 | 2.67765 | -1.4525E-01 | 5.73111E-02 | 1.46406E-01 | -4.74491E-01 | 3.13487E-01 | -1.39652E-01 |
| 6 | -31.4294 | -2.64687E-01 | 3.18828E-01 | -6.74733E-01 | 6.09816E-01 | 6.72829E-03 | -7.80642E-01 |
| 7 | -0.930969 | -1.95465E-01 | 1.88573E-01 | -1.8306E-01 | 9.65919E-02 | -1.44797E-01 | 4.53123E-02 |
| 8 | 3 | -1.20782E-01 | -4.42803E-02 | 8.86399E-02 | -5.43961E-02 | -4.33372E-02 | 5.09685E-02 |
| 9 | 0.75176 | -7.31012E-02 | -8.72535E-02 | 3.57762E-02 | 2.91774E-03 | 9.81419E-03 | 3.40623E-03 |
| 10 | -1.6989 | 2.87498E-01 | -6.30785E-01 | 7.00692E-01 | -4.93787E-01 | 2.77554E-01 | -8.3628E-02 |
| 11 | -1.5337 | 9.98483E-02 | -1.95914E-01 | 1.99956E-01 | -1.33804E-01 | 6.01517E-02 | -1.15447E-02 |
| 12 | -3.21641 | -1.37547E-01 | 1.12017E-01 | -5.03326E-02 | 8.37951E-03 | -8.64107E-04 | 1.17849E-04 |
| 13 | -8.49803 | 9.45821E-03 | -2.40883E-02 | 6.33581E-02 | -4.48417E-02 | 1.24302E-02 | -1.20879E-03 |
| 14 | 5 | -1.11584E-01 | 3.01383E-02 | -3.80918E-03 | 3.55656E-04 | 9.70251E-05 | -2.34195E-05 |
| 15 | -5.75493 | -5.40248E-02 | 1.52886E-02 | -3.71527E-03 | 5.56196E-04 | -4.88225E-05 | 1.8394E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.24 | mm | 0.013 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -57.09 | mm | 0.457 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.89 | mm | 0.0311 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -13.12 | mm | 0.105 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.38 | mm | 0.043 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.43 | mm | 0.0354 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.78 | mm | 0.0142 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -1.8 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
