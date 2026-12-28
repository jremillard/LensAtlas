# Miniature camera lens, 5 elements, 3.66 mm, f/2.05

- lens: US9244256B2/embodiment-5
- source: US9244256B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.66
- f_number: 2.05
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 3.66 mm at f/2.05, with a half field of 39.5 degrees.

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
| 1 | infinity | -0.122 | air | stop |
| 2 | 2.82 | 0.461 | 1.544 / 55.9 | element 1, asphere |
| 3 | -95.775 | 0.11 | air | asphere |
| 4 | 3.155 | 0.28 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.28 | 0.336 | air | asphere |
| 6 | -35.664 | 0.581 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.237 | 0.396 | air | asphere |
| 8 | -0.585 | 0.38 | 1.639 / 23.5 | element 4, asphere |
| 9 | -1.074 | 0.05 | air | asphere |
| 10 | 1.648 | 1.249 | 1.544 / 55.9 | element 5, asphere |
| 11 | 15.055 | 0.8 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.782 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.4739 | -3.0607E-02 | 8.2562E-02 | -4.0922E-01 | 9.4426E-01 | -1.3552E+00 | 1.0455E+00 | -3.4628E-01 |
| 3 | -90 | -5.4434E-02 | 5.5194E-02 | -1.9302E-01 | 2.0538E-01 | -1.9758E-01 | 1.5965E-01 | -7.2472E-02 |
| 4 | -89.501 | 2.0298E-01 | -8.2635E-01 | 2.035E+00 | -3.6318E+00 | 3.9379E+00 | -2.3137E+00 | 5.5518E-01 |
| 5 | -2.5375 | -8.8035E-02 | 4.7447E-02 | -4.1782E-02 | -1.8491E-01 | 3.4235E-01 | -2.5222E-01 | 7.2031E-02 |
| 6 | 56.084 | -1.0199E-01 | 1.3975E-01 | -5.7039E-01 | 1.1766E+00 | -1.4416E+00 | 8.9104E-01 | -2.0522E-01 |
| 7 | -2.3176 | -1.7929E-01 | 1.3288E-01 | -2.8485E-01 | 3.3299E-01 | -1.0866E-01 | -4.8608E-02 | 2.8379E-02 |
| 8 | -1.4837 | 1.0599E-01 | -6.256E-01 | 1.2419E+00 | -1.213E+00 | 7.5247E-01 | -3.0281E-01 | 5.8052E-02 |
| 9 | -0.98738 | 1.2738E-01 | -2.5078E-01 | 3.3971E-01 | -2.0873E-01 | 6.1473E-02 | -6.9672E-03 | 1.1041E-04 |
| 10 | -1.646 | -1.5155E-01 | 9.7755E-02 | -5.5174E-02 | 2.0323E-02 | -4.5978E-03 | 5.7819E-04 | -3.0289E-05 |
| 11 | 36.034 | 3.9043E-02 | -3.9235E-02 | 1.4836E-02 | -3.7747E-03 | 6.1461E-04 | -5.7685E-05 | 2.323E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.66 | mm | 0.0146 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.04 | mm | 0.0403 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.68 | mm | 0.117 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.36 | mm | 0.0349 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.89 | mm | 0.0231 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.29 | mm | 0.0263 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
