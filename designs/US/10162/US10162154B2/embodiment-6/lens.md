# Miniature camera lens, 5 elements, 3.937 mm, f/1.9

- lens: US10162154B2/embodiment-6
- source: US10162154B2
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.937
- f_number: 1.9
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.937 mm at
f/1.9, with a half field of 45 degrees.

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
- Half field: 44.9998 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.01 | air | stop |
| 2 | 2.943308796 | 0.684 | 1.515 / 56.55 | element 1, asphere |
| 3 | -54.3690473 | 0 | air | asphere |
| 4 | infinity | 0.312 | air |  |
| 5 | 13.64121844 | 0.254 | 1.642 / 22.46 | element 2, asphere |
| 6 | 3.485148297 | 0.166 | air | asphere |
| 7 | 4.492662171 | 0.524 | 1.545 / 55.96 | element 3, asphere |
| 8 | 11.60369713 | 0.504 | air | asphere |
| 9 | -42.0228643 | 0.783 | 1.545 / 55.96 | element 4, asphere |
| 10 | -1.258466854 | 0.24 | air | asphere |
| 11 | 3.501550057 | 0.5 | 1.515 / 56.55 | element 5, asphere |
| 12 | 0.869098609 | 0.619 | air | asphere |
| 13 | infinity | 0.42 | 1.517 / 64.13 |  |
| 14 | infinity | 0.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -13.25311 | 5.35274E-02 | -7.790081E-02 | 9.650706E-02 | -1.226943E-01 | 8.103805E-02 | -2.300234E-02 | -1.402131E-03 |
| 3 | 26.49606 | -6.96872E-02 | 1.523584E-02 | -7.941314E-02 | 1.029933E-01 | -8.118393E-02 | 3.451376E-02 | -6.851495E-03 |
| 5 | -89.99811 | -1.488606E-01 | 6.560838E-02 | -1.543685E-01 | 2.057979E-01 | -1.523388E-01 | 5.797725E-02 | -8.970342E-03 |
| 6 | -41.55974 | -2.329743E-02 | -7.915519E-03 | -5.33323E-02 | 1.14314E-01 | -1.032457E-01 | 4.243503E-02 | -6.600565E-03 |
| 7 | -13.85065 | -5.176936E-02 | 1.02074E-01 | -1.501083E-01 | 1.536913E-01 | -9.370095E-02 | 2.946778E-02 | -3.590825E-03 |
| 8 | -90 | -4.350984E-02 | -4.315566E-03 | 2.556405E-02 | -4.438523E-02 | 3.829399E-02 | -1.600865E-02 | 2.63709E-03 |
| 9 | 10.64203 | 7.027566E-03 | -2.839677E-03 | 1.083292E-03 | -9.914815E-03 | 7.15033E-03 | -2.394235E-03 | 2.528301E-04 |
| 10 | -3.793017 | -2.376833E-02 | 4.451361E-02 | -4.222163E-02 | 2.775776E-02 | -1.1373E-02 | 2.420599E-03 | -2.00275E-04 |
| 11 | -89.99961 | -6.328211E-02 | 6.218299E-03 | 4.975373E-04 | 4.355232E-04 | -1.85149E-04 | 2.310632E-05 | -9.677654E-07 |
| 12 | -4.176891 | -5.411147E-02 | 1.744665E-02 | -4.287968E-03 | 7.087056E-04 | -7.556891E-05 | 4.629482E-06 | -1.232801E-07 |

| surface | A18 |
|---|---|
| 2 | 5.170214E-05 |
| 3 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.937 | mm | 0.0157 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.43 | mm | 0.0434 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.3 | mm | 0.0584 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.08 | mm | 0.105 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.359 | mm | 0.0189 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.394 | mm | 0.0192 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
- **Doubtful value** `f_element2` (calculated -7.36345): printed focal lengths are computed at the
  555 nm reference wavelength; the V=22.46 index is a d-line value.
