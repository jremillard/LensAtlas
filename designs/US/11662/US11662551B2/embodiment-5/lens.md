# Miniature camera lens, 4 elements, 1.78 mm, f/1.94

- lens: US11662551B2/embodiment-5
- source: US11662551B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.78
- f_number: 1.94
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 1.78 mm at f/1.94, with a half field of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.042 | air | stop |
| 2 | 3.739 | 0.6 | 1.545 / 56.1 | element 1, asphere |
| 3 | -2.979 | 0.142 | air | asphere |
| 4 | 1.214 | 0.392 | 1.669 / 19.5 | element 2, asphere |
| 5 | 0.827 | 0.309 | air | asphere |
| 6 | -1.41 | 0.676 | 1.639 / 23.5 | element 3, asphere |
| 7 | -0.585 | 0.03 | air | asphere |
| 8 | 1.35 | 0.39 | 1.66 / 20.4 | element 4, asphere |
| 9 | 0.642 | 0.5 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.133 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -99 | -3.343E-02 | -1.2886E+00 | 2.3483E+00 | -7.7954E+00 | 0 | 0 | 0 |
| 3 | 18.952 | -2.0564E+00 | 6.3286E+00 | -1.3365E+01 | 1.312E+01 | 0 | 0 | 0 |
| 4 | -32.031 | -5.8698E-01 | -8.5441E+00 | 4.8786E+01 | -1.3391E+02 | 2.0132E+02 | -1.2636E+02 | 0 |
| 5 | -0.28963 | -1.0592E+00 | -1.1965E-01 | 5.284E+00 | -1.4433E+01 | 1.7027E+01 | -8.2658E+00 | 0 |
| 6 | 0.84258 | 5.077E-01 | -7.5861E-02 | -8.912E-01 | 6.2184E+00 | -1.6401E+01 | 2.0165E+01 | -1.0001E+01 |
| 7 | -2.2961 | -3.5068E-01 | 2.6282E-01 | 7.1284E-01 | -3.4333E+00 | 6.4016E+00 | -5.1806E+00 | 1.5925E+00 |
| 8 | -0.5372 | -7.1456E-01 | 1.3929E+00 | -2.1589E+00 | 2.2301E+00 | -1.4194E+00 | 4.9114E-01 | -6.9761E-02 |
| 9 | -5.2195 | -5.3751E-01 | 9.9759E-01 | -1.4041E+00 | 1.2903E+00 | -7.2436E-01 | 2.1879E-01 | -2.6861E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.78 | mm | 0.00712 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.14 | mm | 0.0251 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.54 | mm | 0.0523 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.19 | mm | 0.00952 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.38 | mm | 0.019 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants.
