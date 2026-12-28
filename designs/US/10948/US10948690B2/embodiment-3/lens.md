# Miniature camera lens, 5 elements, 6.51 mm, f/2.45

- lens: US10948690B2/embodiment-3
- source: US10948690B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.51
- f_number: 2.45
- half_field_deg: 21.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 6.51 mm at f/2.45, with a half field of 21.6 degrees.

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
- Half field: 21.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.57 | air | stop |
| 2 | 1.681 | 0.994 | 1.545 / 56.1 | element 1, asphere |
| 3 | -2.564 | 0.045 | air | asphere |
| 4 | -2.272 | 0.448 | 1.671 / 19.3 | element 2, asphere |
| 5 | -2.85 | 0.053 | air | asphere |
| 6 | -5.495 | 0.23 | 1.544 / 56 | element 3, asphere |
| 7 | 2.175 | 0.216 | air | asphere |
| 8 | infinity | 0.134 | air |  |
| 9 | 6.246 | 0.23 | 1.544 / 56 | element 4, asphere |
| 10 | 3.521 | 1.954 | air | asphere |
| 11 | -4.025 | 0.625 | 1.544 / 56 | element 5, asphere |
| 12 | -202.925 | 0.3 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.261 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.25997 | -3.1946E-03 | 1.0177E-02 | -1.4079E-02 | 8.0393E-03 | -2.5438E-03 | 0 | 0 |
| 3 | -13.029 | 1.3026E-01 | -1.854E-01 | 2.0752E-01 | -1.3561E-01 | 4.4815E-02 | -6.0923E-03 | 0 |
| 4 | -2.9493 | 2.402E-01 | -3.0128E-01 | 3.1981E-01 | -1.7922E-01 | 2.9081E-02 | 1.4025E-02 | -5.2102E-03 |
| 5 | 2.47 | 4.4609E-01 | -8.0135E-01 | 1.4103E+00 | -1.4971E+00 | 1.0433E+00 | -4.7852E-01 | 1.0141E-01 |
| 6 | 9.1769 | 3.8388E-01 | -7.8543E-01 | 1.4696E+00 | -1.3422E+00 | 5.9212E-01 | -6.0633E-02 | -2.2614E-02 |
| 7 | -15.021 | 6.3216E-03 | 1.0386E-01 | -4.6635E-01 | 1.2158E+00 | -1.5197E+00 | 8.9438E-01 | -1.3962E-01 |
| 9 | -11.31 | -2.7609E-01 | 5.1427E-01 | -2.1194E+00 | 5.2778E+00 | -7.587E+00 | 5.6873E+00 | -1.7476E+00 |
| 10 | 3.402 | -1.5432E-01 | 4.3799E-01 | -1.3613E+00 | 2.888E+00 | -3.4738E+00 | 2.1951E+00 | -5.6741E-01 |
| 11 | -0.74331 | -1.2151E-01 | 1.1527E-01 | -9.1984E-02 | 5.432E-02 | -2.2232E-02 | 6.1902E-03 | -1.1102E-03 |
| 12 | -90 | -1.53E-01 | 5.4946E-02 | 4.7362E-03 | -2.1483E-02 | 1.3568E-02 | -4.5693E-03 | 9.0021E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 1.1471E-04 | -5.1569E-06 |
| 12 | -9.8322E-05 | 4.6372E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.51 | mm | 0.026 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.03 | mm | 0.0162 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -24.26 | mm | 0.194 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.83 | mm | 0.0226 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -15.29 | mm | 0.122 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.56 | mm | 0.0605 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
