# Wide-angle lens, 5 elements, 2.5 mm, f/2.8

- lens: US9435985B2/embodiment-5
- source: US9435985B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.5
- f_number: 2.8
- half_field_deg: 50.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 2.5 mm at f/2.8, with a half field of 50.1 degrees.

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
- Half field: 50.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.176 | 0.32 | 1.544 / 55.9 | element 1, asphere |
| 2 | 4.474 | 0.697 | air | asphere |
| 3 | infinity | -0.003 | air | stop |
| 4 | 6.253 | 0.533 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.535 | 0.355 | air | asphere |
| 6 | -1.235 | 0.25 | 1.639 / 23.5 | element 3, asphere |
| 7 | -8.806 | 0.052 | air | asphere |
| 8 | -6.465 | 1.109 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.761 | 0.05 | air | asphere |
| 10 | 2.036 | 0.588 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.683 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.408 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.4434 | 6.5914E-02 | 1.8595E-03 | -2.8179E-02 | 4.1303E-02 | -2.0429E-02 | 2.0163E-04 | 0 |
| 2 | -84.11 | 2.206E-01 | -1.1992E-01 | -2.3857E-02 | 3.0812E-01 | -3.7592E-01 | 1.2341E-01 | 0 |
| 4 | -89.916 | -2.0039E-01 | 1.2025E+00 | -1.8768E+01 | 9.4315E+01 | -1.852E+02 | 0 | 0 |
| 5 | 2.6266 | -2.1223E-01 | -3.4746E-01 | 7.4058E-01 | -1.0545E+00 | -8.4871E-01 | 0 | 0 |
| 6 | -2.3033 | -6.1253E-01 | -3.0202E-01 | 1.8917E+00 | -1.4221E+00 | 1.3069E-01 | 0 | 0 |
| 7 | -68.953 | -1.9511E-01 | -2.5533E-01 | 9.1083E-01 | -8.3636E-01 | 2.5291E-01 | 0 | 0 |
| 8 | 24.232 | 9.6896E-02 | -5.2736E-01 | 9.3599E-01 | -9.0369E-01 | 5.5958E-01 | -2.3637E-01 | 5.241E-02 |
| 9 | -2.0676 | -9.6949E-02 | 4.663E-02 | -4.0235E-03 | -3.7489E-02 | 4.2391E-02 | -1.0996E-02 | 0 |
| 10 | -30.595 | -1.3412E-02 | -4.1871E-02 | 3.0795E-02 | -1.027E-02 | 1.8866E-03 | -1.8238E-04 | 7.2234E-06 |
| 11 | -4.1511 | -7.4148E-02 | 3.1737E-02 | -1.1249E-02 | 2.6005E-03 | -3.5321E-04 | 2.4751E-05 | -6.705E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 83.64 | mm | 0.669 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.32 | mm | 0.0186 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.28 | mm | 0.0182 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.48 | mm | 0.0118 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.23 | mm | 0.0178 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
