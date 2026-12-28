# Miniature camera lens, 6 elements, 4.4 mm, f/2.5

- lens: US9366841B2/example-3
- source: US9366841B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.4
- f_number: 2.5
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.4 mm at f/2.5, with a half field of 33 degrees.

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
- Half field: 33.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.116 | 0.551 | 1.535 / 56.1 | element 1, asphere |
| 2 | -7.599 | -0.025 | air | asphere |
| 3 | infinity | 0.16 | air | stop |
| 4 | 2.39 | 0.354 | 1.6355 / 24 | element 2, asphere |
| 5 | 1.004 | 0.156 | air | asphere |
| 6 | 1.789 | 0.619 | 1.535 / 56.1 | element 3, asphere |
| 7 | -8.278 | 0.551 | air | asphere |
| 8 | -1.271 | 0.402 | 1.6142 / 26 | element 4, asphere |
| 9 | -1.843 | 0.023 | air | asphere |
| 10 | 3.656 | 0.492 | 1.535 / 56.1 | element 5, asphere |
| 11 | -1.991 | 0.161 | air | asphere |
| 12 | -3.502 | 0.349 | 1.535 / 56.1 | element 6, asphere |
| 13 | 1.956 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.107 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.1565 | -6.19E-03 | 1.204E-02 | -3.11E-02 | 1.757E-02 | 1.462E-03 | -4.37E-03 | 0 |
| 2 | -393.3 | 3.189E-02 | -1.1E-02 | 2.523E-02 | -5.143E-02 | 1.388E-02 | 4.468E-03 | 0 |
| 4 | -14.07 | 1.397E-02 | -1.095E-02 | 5.538E-02 | -7.193E-02 | 2.032E-03 | 3.502E-03 | -2.582E-03 |
| 5 | -5.132 | 3.611E-02 | -1.233E-02 | -1.242E-02 | -2.266E-03 | -6.22E-04 | -6.606E-03 | -1.153E-02 |
| 6 | -7.612 | 1.627E-02 | 1.227E-02 | -6.782E-03 | 3.4E-02 | -1.66E-02 | -1.613E-03 | -2.404E-03 |
| 7 | -19.88 | -1.612E-02 | 1.547E-02 | -7.175E-02 | 5.162E-02 | -6.116E-03 | -1.47E-03 | 2.681E-04 |
| 8 | 0.3845 | 2.391E-01 | -1.544E-01 | 1.264E-01 | -2.749E-02 | -5.408E-03 | -5.93E-03 | 0 |
| 9 | -0.4583 | -4.857E-02 | 4.264E-02 | 2.085E-03 | -4.194E-03 | -5.846E-03 | 0 | 0 |
| 10 | -7.81 | -1.355E-01 | 3.89E-02 | -1.125E-02 | -1.195E-03 | -1.604E-03 | 0 | 0 |
| 11 | -24.85 | 3.149E-02 | -1.625E-02 | -2.313E-03 | 4.426E-04 | 1.64E-04 | 0 | 0 |
| 12 | -3.227 | 1.364E-03 | 3.79E-03 | 8.474E-05 | -3.919E-05 | -3.888E-05 | 1.597E-06 | 1.48E-06 |
| 13 | -20.78 | -4.456E-02 | 6.05E-03 | -6.68E-04 | 1.251E-05 | 8.848E-06 | 9.305E-07 | -2.851E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.19 | mm | 0.0335 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.03 | mm | 0.0722 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.48 | mm | 0.0198 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.29 | mm | 0.0183 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
