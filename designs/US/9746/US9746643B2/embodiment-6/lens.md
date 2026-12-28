# Miniature camera lens, 5 elements, 4.689 mm, f/1.8

- lens: US9746643B2/embodiment-6
- source: US9746643B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.689
- f_number: 1.8
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.689 mm at
f/1.8, with a half field of 38 degrees.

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
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.161 | air | stop |
| 2 | 3.01192719 | 0.733 | 1.565 / 58 | element 1, asphere |
| 3 | 9.421637837 | 0.507 | air | asphere |
| 4 | 3.43459039 | 0.354 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.312881196 | 0.381 | air | asphere |
| 6 | 31.28111475 | 0.939 | 1.565 / 58 | element 3, asphere |
| 7 | -7.326192096 | 0.565 | air | asphere |
| 8 | -3.376711742 | 0.871 | 1.565 / 58 | element 4, asphere |
| 9 | -1.287601945 | 0.05 | air | asphere |
| 10 | 2.900744957 | 0.78 | 1.583 / 30.2 | element 5, asphere |
| 11 | 1.078636748 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.13 |  |
| 13 | infinity | 1.063 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -4.535402 | 2.08275E-02 | 7.145606E-04 | -2.543825E-03 | 8.565422E-04 | 2.729945E-04 | -2.170476E-04 |
| 3 | -27.15541 | -1.073248E-02 | 3.186801E-03 | -1.975121E-03 | -6.414664E-04 | 4.53282E-04 | -2.132353E-04 |
| 4 | -12.60125 | -5.261525E-02 | -5.093252E-03 | -1.59244E-03 | 5.578372E-04 | 2.855392E-04 | -3.628428E-04 |
| 5 | -5.105631 | -3.206506E-02 | -7.282021E-04 | 1.658718E-03 | -3.523094E-04 | -1.912872E-04 | 4.530383E-05 |
| 6 | 50 | -9.901981E-03 | 7.496969E-04 | -4.089758E-05 | 8.234584E-05 | -4.010367E-04 | 7.916187E-05 |
| 7 | -18.59382 | -1.596918E-02 | -3.446354E-03 | 8.044274E-04 | 1.656935E-05 | -1.337763E-04 | 1.688031E-05 |
| 8 | -16.70156 | -1.526929E-02 | -3.824708E-04 | -6.977028E-04 | -1.403571E-04 | -1.648954E-05 | 1.256451E-05 |
| 9 | -3.375565 | -2.365253E-02 | 1.681813E-03 | -2.547813E-04 | -1.681747E-04 | -1.593035E-05 | 1.076519E-05 |
| 10 | -14.42939 | -1.723102E-02 | -2.048496E-03 | 3.394994E-05 | 5.267951E-05 | 8.642871E-06 | -2.259826E-06 |
| 11 | -4.631718 | -1.698217E-02 | 8.623572E-04 | -7.206398E-05 | -2.098743E-08 | 6.974444E-07 | -6.501014E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.68853 | mm | 0.0188 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.501 | mm | 0.06 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.346 | mm | 0.0988 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.566 | mm | 0.0845 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.191 | mm | 0.0255 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.478 | mm | 0.0278 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
