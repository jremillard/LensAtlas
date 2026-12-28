# Miniature camera lens, 8 elements, 5.67 mm, f/1.51

- lens: US11314050B2/embodiment-7
- source: US11314050B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.67
- f_number: 1.51
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system,
image capturing unit and electronic device". It has 8 elements and 16 aspheric surfaces. The focal
length is 5.67 mm at f/1.51, with a half field of 39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.533 | air | stop |
| 2 | 3.415 | 0.888 | 1.545 / 56.1 | element 1, asphere |
| 3 | 18.869 | 0.035 | air | asphere |
| 4 | 3.701 | 0.31 | 1.669 / 19.5 | element 2, asphere |
| 5 | 2.819 | 0.386 | air | asphere |
| 6 | 5.625 | 0.324 | 1.669 / 19.5 | element 3, asphere |
| 7 | 5.334 | 0.048 | air | asphere |
| 8 | infinity | 0.195 | air |  |
| 9 | 8.799 | 0.34 | 1.669 / 19.5 | element 4, asphere |
| 10 | 8.7 | 0.09 | air | asphere |
| 11 | 57.035 | 1.144 | 1.544 / 56 | element 5, asphere |
| 12 | -4.646 | 0.198 | air | asphere |
| 13 | -1.695 | 0.39 | 1.669 / 19.5 | element 6, asphere |
| 14 | -2.166 | 0.035 | air | asphere |
| 15 | 1.985 | 0.556 | 1.544 / 56 | element 7, asphere |
| 16 | 2.587 | 1.016 | air | asphere |
| 17 | 3.616 | 0.51 | 1.545 / 56.1 | element 8, asphere |
| 18 | 2.018 | 0.6 | air | asphere |
| 19 | infinity | 0.21 | 1.517 / 64.2 |  |
| 20 | infinity | 0.578 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.7504 | 4.9695E-03 | 1.834E-03 | -1.8037E-03 | 8.7042E-04 | -2.3479E-04 | 3.1579E-05 | -1.936E-06 |
| 3 | 0 | -1.6207E-02 | 7.8154E-03 | -3.6175E-03 | 1.4743E-03 | -4.2717E-04 | 6.519E-05 | -3.7468E-06 |
| 4 | -1.0965 | -2.8445E-02 | 2.0141E-03 | -1.6842E-03 | 2.2951E-03 | -9.7879E-04 | 1.7159E-04 | -8.3518E-06 |
| 5 | 0.13351 | -2.2187E-02 | -9.6625E-03 | 4.3351E-03 | -1.5205E-03 | 4.5373E-04 | -1.4707E-04 | 2.3364E-05 |
| 6 | -0.33437 | -2.3183E-02 | 5.8441E-03 | -7.3937E-03 | 2.5521E-03 | -6.4085E-04 | 9.8782E-05 | -4.8487E-06 |
| 7 | -1.9277 | -3.5738E-02 | 9.5618E-03 | -7.3112E-03 | 2.0227E-03 | 2.3595E-04 | -1.802E-04 | 1.6476E-05 |
| 9 | 0 | -3.5647E-02 | 2.0027E-03 | -4.3317E-03 | 9.4333E-04 | 2.1208E-03 | -1.3869E-03 | 3.1895E-04 |
| 10 | 0.64462 | -2.9396E-02 | 1.9626E-02 | -2.7609E-02 | 1.9168E-02 | -6.8961E-03 | 1.2421E-03 | -8.7541E-05 |
| 11 | 0 | -2.0362E-02 | 2.7805E-02 | -3.0796E-02 | 1.6077E-02 | -2.7614E-03 | -1.1717E-03 | 6.8926E-04 |
| 12 | -0.11099 | -3.8398E-02 | 1.4928E-02 | -2.5175E-03 | -4.7988E-03 | 4.2828E-03 | -1.6293E-03 | 3.2872E-04 |
| 13 | -1 | 7.028E-02 | -5.4183E-02 | 3.7564E-02 | -2.0107E-02 | 7.9536E-03 | -2.0365E-03 | 3.0698E-04 |
| 14 | -1 | 3.2205E-02 | -2.6309E-02 | 1.8723E-02 | -8.4381E-03 | 2.648E-03 | -5.5793E-04 | 7.673E-05 |
| 15 | -1 | -4.6607E-02 | 1.3183E-02 | -6.8213E-03 | 2.1927E-03 | -4.8423E-04 | 7.4023E-05 | -7.5083E-06 |
| 16 | -1 | 2.3749E-03 | -8.8938E-03 | 1.592E-03 | -9.2175E-05 | -9.2374E-06 | 1.8687E-06 | -1.1342E-07 |
| 17 | -1 | -9.2672E-02 | 2.1419E-02 | -3.8325E-03 | 6.4837E-04 | -9.2158E-05 | 9.2698E-06 | -5.9028E-07 |
| 18 | -1 | -1.0166E-01 | 2.8558E-02 | -6.7977E-03 | 1.2148E-03 | -1.5413E-04 | 1.31E-05 | -6.9446E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | -2.8389E-05 | 0 |
| 10 | -3.9294E-07 | 0 |
| 11 | -1.2876E-04 | 8.5004E-06 |
| 12 | -3.4638E-05 | 1.5362E-06 |
| 13 | -2.4027E-05 | 6.9831E-07 |
| 14 | -6.3825E-06 | 2.4385E-07 |
| 15 | 4.536E-07 | -1.2119E-08 |
| 16 | 1.9103E-09 | 3.4886E-11 |
| 17 | 2.1104E-08 | -3.2117E-10 |
| 18 | 2.0531E-08 | -2.5726E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.67 | mm | 0.0227 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.5 | mm | 0.06 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -20.59 | mm | 0.165 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -278.48 | mm | 2.23 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3093.1 | mm | 24.7 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.95 | mm | 0.0636 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -17.41 | mm | 0.139 | printed | TABLE-US-00018 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 11.83 | mm | 0.0946 | printed | TABLE-US-00018 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -9.44 | mm | 0.0755 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
