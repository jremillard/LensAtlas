# Miniature camera lens, 5 elements, 3.53 mm, f/2.15

- lens: US9182572B2/embodiment-1
- source: US9182572B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.53
- f_number: 2.15
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 3.53 mm at f/2.15, with a half field of 39.5 degrees.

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
| 1 | infinity | -0.199 | air | stop |
| 2 | 1.549 | 0.505 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.902 | 0.225 | air | asphere |
| 4 | -2.592 | 0.2 | 1.639 / 23.5 | element 2, asphere |
| 5 | -13.787 | 0.123 | air | asphere |
| 6 | 1.79 | 0.422 | 1.544 / 55.9 | element 3, asphere |
| 7 | -31.957 | 0.606 | air | asphere |
| 8 | -0.889 | 0.342 | 1.639 / 23.5 | element 4, asphere |
| 9 | -1.315 | 0.199 | air | asphere |
| 10 | 1.306 | 0.75 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.267 | 0.726 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.184 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.86115 | 6.1672E-03 | 1.0049E-01 | -5.9482E-01 | 1.1826E+00 | -1.2411E+00 | 4.3565E-01 | 0 |
| 3 | -1 | -7.7832E-03 | -5.8571E-01 | 2.1414E+00 | -6.0806E+00 | 7.9504E+00 | -3.733E+00 | 0 |
| 4 | -1.5418 | 6.463E-02 | -4.4718E-01 | 1.6989E+00 | -4.3416E+00 | 6.5517E+00 | -4.0881E+00 | 5.9789E-01 |
| 5 | 68.51 | -8.7614E-02 | -1.3681E-01 | 1.407E+00 | -3.0745E+00 | 3.849E+00 | -2.0934E+00 | 2.5116E-01 |
| 6 | -2.9761 | -1.1164E-01 | -1.5728E-02 | 2.1199E-01 | -3.3562E-01 | 1.3979E-01 | 6.98E-02 | -4.6189E-02 |
| 7 | -1 | 1.08E-01 | -2.6748E-01 | 3.1495E-01 | -2.6471E-01 | 1.5528E-01 | -4.9192E-02 | 6.2746E-03 |
| 8 | -5.4466 | -2.9125E-01 | 7.2114E-01 | -1.652E+00 | 2.4649E+00 | -2.0175E+00 | 8.5992E-01 | -1.5374E-01 |
| 9 | -0.49166 | 7.2238E-02 | 7.2433E-02 | -2.2627E-01 | 3.1937E-01 | -1.9262E-01 | 5.192E-02 | -5.2503E-03 |
| 10 | -7.6709 | -6.8203E-02 | -2.6419E-02 | 4.2274E-02 | -2.483E-02 | 7.5737E-03 | -1.1451E-03 | 6.8272E-05 |
| 11 | -4.5916 | -6.3577E-02 | 1.8826E-02 | -3.4738E-03 | -1.5197E-04 | 1.6994E-04 | -3.053E-05 | 2.1036E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.53 | mm | 0.0141 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.39 | mm | 0.0351 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.03 | mm | 0.0402 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.13 | mm | 0.025 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.24 | mm | 0.0499 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 13.9 | mm | 0.111 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
