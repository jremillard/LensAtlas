# Miniature camera lens, 6 elements, 3.94 mm, f/2.25

- lens: US9977222B2/embodiment-7
- source: US9977222B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.94
- f_number: 2.25
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.94 mm at f/2.25, with a half field of 39.1 degrees.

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
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3 | air | stop |
| 2 | 1.376 | 0.494 | 1.544 / 55.9 | element 1, asphere |
| 3 | 6.39 | 0.111 | air | asphere |
| 4 | 12.787 | 0.23 | 1.639 / 23.3 | element 2, asphere |
| 5 | 2.826 | 0.177 | air | asphere |
| 6 | infinity | 0.036 | air |  |
| 7 | 4.105 | 0.329 | 1.544 / 55.9 | element 3, asphere |
| 8 | -96.171 | 0.277 | air | asphere |
| 9 | -1.688 | 0.302 | 1.639 / 23.3 | element 4, asphere |
| 10 | -1.986 | 0.246 | air | asphere |
| 11 | 2.825 | 0.367 | 1.544 / 55.9 | element 5, asphere |
| 12 | 2.593 | 0.285 | air | asphere |
| 13 | 2.628 | 0.591 | 1.535 / 55.8 | element 6, asphere |
| 14 | 1.629 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.336 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.2505 | 9.3955E-03 | -5.2465E-03 | 1.4106E-01 | -4.9306E-01 | 7.1251E-01 | -4.2279E-01 | 0 |
| 3 | -15.592 | -1.292E-01 | 2.4227E-01 | -4.0069E-01 | 6.4843E-01 | -8.0996E-01 | 3.3622E-01 | 0 |
| 4 | -77.637 | -2.9498E-01 | 8.1006E-01 | -1.186E+00 | 1.4534E+00 | -1.3739E+00 | 6.0887E-01 | 0 |
| 5 | -54.142 | 2.0715E-02 | 3.6564E-02 | 5.7966E-01 | -1.2419E+00 | 1.2088E+00 | -3.3569E-01 | 0 |
| 7 | 2.551 | -1.7051E-01 | -1.9471E-01 | 8.2041E-01 | -1.9515E+00 | 2.2486E+00 | -8.0409E-01 | 0 |
| 8 | 33.789 | -4.4707E-02 | -7.5462E-02 | -9.9864E-02 | 1.5529E-01 | -3.9315E-02 | 1.0134E-01 | -3.8986E-02 |
| 9 | -2.2449 | 6.4775E-02 | -9.3866E-02 | 1.7564E-01 | -3.786E-01 | 5.0336E-01 | -2.3621E-01 | 0 |
| 10 | -3.5517 | 3.7056E-03 | -1.1357E-01 | 2.9245E-01 | -3.9079E-01 | 3.9861E-01 | -2.249E-01 | 4.8042E-02 |
| 11 | -1.8943 | -4.2169E-02 | -9.3687E-02 | -3.5761E-03 | 9.3846E-02 | -8.981E-02 | 3.3752E-02 | -4.4192E-03 |
| 12 | -26.644 | 8.435E-02 | -2.1017E-01 | 1.5635E-01 | -6.9465E-02 | 1.6722E-02 | -1.7573E-03 | 3.8924E-05 |
| 13 | -0.00031014 | -3.3224E-01 | 1.1941E-01 | -2.1979E-02 | 3.7283E-03 | -8.1727E-04 | 1.1714E-04 | -6.571E-06 |
| 14 | -1.0064 | -2.8496E-01 | 1.4101E-01 | -5.8553E-02 | 1.7485E-02 | -3.2544E-03 | 3.2772E-04 | -1.3439E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.94 | mm | 0.0158 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.12 | mm | 0.025 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.73 | mm | 0.0458 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.25 | mm | 0.058 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -29.07 | mm | 0.233 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -131.22 | mm | 1.05 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -10.1 | mm | 0.0808 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
