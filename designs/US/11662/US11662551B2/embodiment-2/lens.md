# Miniature camera lens, 4 elements, 2.68 mm, f/2.2

- lens: US11662551B2/embodiment-2
- source: US11662551B2
- example: Embodiment 2, TABLE-US-00003 in text.md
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
| 1 | infinity | -0.261 | air | stop |
| 2 | 0.837 | 0.473 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.043 | 0.118 | air | asphere |
| 4 | 4.749 | 0.169 | 1.669 / 19.4 | element 2, asphere |
| 5 | 2.093 | 0.139 | air | asphere |
| 6 | infinity | 0.171 | air |  |
| 7 | -3.7 | 0.364 | 1.669 / 19.4 | element 3, asphere |
| 8 | -4.099 | 0.306 | air | asphere |
| 9 | 1.152 | 0.334 | 1.583 / 30.2 | element 4, asphere |
| 10 | 0.785 | 0.3 | air | asphere |
| 11 | infinity | 0.11 | 1.517 / 64.2 |  |
| 12 | infinity | 0.314 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.92979 | 1.7316E-01 | 4.9374E-01 | -2.5737E+00 | 1.2988E+01 | -2.95E+01 | 2.8477E+01 | 0 |
| 3 | 10.532 | -2.1693E-01 | -2.8913E-01 | 2.728E+00 | 6.8648E-01 | -3.2227E+01 | 6.2084E+01 | 0 |
| 4 | -89.8 | -5.5886E-01 | 1.8792E+00 | -6.3439E+00 | 3.6009E+01 | -1.1161E+02 | 1.3045E+02 | 0 |
| 5 | -6.9512 | -4.527E-01 | 6.5559E+00 | -5.8914E+01 | 3.5566E+02 | -1.0614E+03 | 1.2752E+03 | 0 |
| 7 | -90 | -8.3589E-01 | 2.9958E+00 | -1.7977E+01 | 8.1767E+01 | -2.5224E+02 | 4.7725E+02 | -5.1216E+02 |
| 8 | -8.8966 | -1.1203E+00 | 5.4685E+00 | -2.0177E+01 | 5.4077E+01 | -8.6204E+01 | 7.1262E+01 | -2.37E+01 |
| 9 | -13.278 | -1.6362E+00 | 3.1311E+00 | -3.9884E+00 | 4.5499E+00 | -4.0424E+00 | 2.2666E+00 | -6.873E-01 |
| 10 | -7.7916 | -9.4414E-01 | 1.832E+00 | -3.0269E+00 | 3.8621E+00 | -3.4606E+00 | 1.9848E+00 | -6.4284E-01 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 8.5756E-02 |
| 10 | 8.8576E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.68 | mm | 0.0107 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.97 | mm | 0.0158 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.74 | mm | 0.0459 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -89.71 | mm | 0.718 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.35 | mm | 0.0508 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
