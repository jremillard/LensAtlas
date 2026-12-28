# Miniature camera lens, 4 elements, 2.68 mm, f/2.2

- lens: US11662551B2/embodiment-8
- source: US11662551B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.68
- f_number: 2.2
- half_field_deg: 30.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 2.68 mm at f/2.2, with a half field of 30.6 degrees.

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
- Half field: 30.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.256 | air | stop |
| 2 | 0.852 | 0.421 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.467 | 0.144 | air | asphere |
| 4 | 3.203 | 0.166 | 1.669 / 19.4 | element 2, asphere |
| 5 | 1.496 | 0.159 | air | asphere |
| 6 | infinity | 0.192 | air |  |
| 7 | -5.397 | 0.303 | 1.669 / 19.4 | element 3, asphere |
| 8 | -3.789 | 0.344 | air | asphere |
| 9 | 1.308 | 0.35 | 1.592 / 29.4 | element 4, asphere |
| 10 | 0.859 | 0.3 | air | asphere |
| 11 | infinity | 0.11 | 1.517 / 64.2 |  |
| 12 | infinity | 0.313 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.94288 | 1.7245E-01 | 4.4411E-01 | -2.2665E+00 | 1.2308E+01 | -3.0302E+01 | 3.2641E+01 | 0 |
| 3 | 12.813 | -2.1314E-01 | 3.4514E-02 | 1.2996E+00 | 3.1044E+00 | -3.2444E+01 | 6.1845E+01 | 0 |
| 4 | -82.143 | -5.2676E-01 | 1.6402E+00 | -7.0001E+00 | 4.0904E+01 | -1.294E+02 | 1.6207E+02 | 0 |
| 5 | -6.5369 | -4.8301E-01 | 6.2861E+00 | -5.6951E+01 | 3.6354E+02 | -1.1781E+03 | 1.5328E+03 | 0 |
| 7 | -49.819 | -7.8174E-01 | 3.3425E+00 | -1.8535E+01 | 8.0868E+01 | -2.5179E+02 | 4.8281E+02 | -4.5762E+02 |
| 8 | -6.6259 | -1.149E+00 | 5.4504E+00 | -1.9975E+01 | 5.407E+01 | -8.6555E+01 | 7.0847E+01 | -2.3037E+01 |
| 9 | -10.135 | -1.6448E+00 | 3.1184E+00 | -3.9865E+00 | 4.5533E+00 | -4.0407E+00 | 2.2663E+00 | -6.8774E-01 |
| 10 | -7.1654 | -9.3988E-01 | 1.8102E+00 | -3.0154E+00 | 3.8655E+00 | -3.4624E+00 | 1.9833E+00 | -6.4325E-01 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 8.5796E-02 |
| 10 | 8.9132E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.68 | mm | 0.0107 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.97 | mm | 0.0158 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.36 | mm | 0.0349 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 17.68 | mm | 0.141 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.95 | mm | 0.0476 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
