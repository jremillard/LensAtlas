# Wide-angle lens, 6 elements, 1.12 mm, f/2.05

- lens: US10782506B2/embodiment-3
- source: US10782506B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.12
- f_number: 2.05
- half_field_deg: 94
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 1.12 mm at f/2.05, with a half field of 94 degrees.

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
| 1 | -5.964 | 0.5 | 1.545 / 56 | element 1, asphere |
| 2 | 2.616 | 1.036 | air | asphere |
| 3 | -1.475 | 0.798 | 1.56 / 45 | element 2, asphere |
| 4 | -1.631 | 0.082 | air | asphere |
| 5 | 1.58 | 0.364 | 1.545 / 56 | element 3, asphere |
| 6 | -4.498 | -0.026 | air | asphere |
| 7 | infinity | 0.333 | air | stop |
| 8 | -100 | 0.884 | 1.545 / 56 | element 4, asphere |
| 9 | -0.606 | 0.08 | air | asphere |
| 10 | -0.356 | 0.22 | 1.688 / 18.7 | element 5, asphere |
| 11 | -0.935 | 0.114 | air | asphere |
| 12 | 0.648 | 0.271 | 1.639 / 23.5 | element 6, asphere |
| 13 | 0.89 | 0.3 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.444 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.97556 | 8.6072E-02 | -2.1978E-02 | 2.8381E-03 | -1.5018E-04 | 0 |
| 2 | 0.86927 | 1.1879E-01 | 3.7734E-02 | 1.7197E-02 | -1.2846E-02 | 0 |
| 3 | -1.0256 | -4.5856E-03 | -4.6693E-02 | 1.7391E-01 | -8.7496E-02 | 0 |
| 4 | 2.1482 | 1.498E-01 | 1.733E-01 | -4.504E-02 | 5.0967E-01 | 0 |
| 5 | 3.253 | -1.6627E-01 | -2.6848E-01 | 2.0968E-01 | 0 | 0 |
| 6 | 49.995 | -1.7469E-01 | -8.1279E-02 | 9.1083E-02 | 2.5621E+00 | 0 |
| 8 | -17.021 | -3.08E-01 | 6.0083E-01 | -5.0777E+00 | 8.8068E+00 | 0 |
| 9 | -1.767 | 6.018E-01 | -4.4538E+00 | 9.3229E+00 | -8.9467E+00 | 3.9855E+00 |
| 10 | -2.949 | -5.8803E-01 | 2.3192E+00 | -7.0469E+00 | 1.2369E+01 | -7.9835E+00 |
| 11 | -3.146 | -1.8358E-01 | 1.7277E+00 | -2.9542E+00 | 2.4271E+00 | -8.2578E-01 |
| 12 | -5.918 | -2.7177E-01 | 7.3054E-02 | 1.4393E-02 | 1.2347E-02 | -7.915E-03 |
| 13 | -1.805 | -6.1247E-01 | 6.0525E-01 | -5.1498E-01 | 2.5819E-01 | -5.0153E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.12 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.27 | mm | 0.0262 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 32.86 | mm | 0.263 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.19 | mm | 0.0175 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.12 | mm | 0.00896 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -0.99 | mm | 0.00792 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
