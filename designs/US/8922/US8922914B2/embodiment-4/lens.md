# Miniature camera lens, 4 elements, 1.62 mm, f/2.08

- lens: US8922914B2/embodiment-4
- source: US8922914B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.62
- f_number: 2.08
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.62 mm at f/2.08, with a half field
of 37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.074 | air | stop |
| 2 | 0.87 | 0.336 | 1.544 / 55.9 | element 1, asphere |
| 3 | 6.337 | 0.144 | air | asphere |
| 4 | -7.468 | 0.2 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.832 | 0.12 | air | asphere |
| 6 | -2.722 | 0.39 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.356 | 0.03 | air | asphere |
| 8 | 1.867 | 0.2 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.327 | 0.4 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.171 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1743 | 9.9589E-02 | -1.3397E+00 | 9.3531E+00 | -5.74E+01 | 0 | 0 | 0 |
| 3 | -90 | -8.786E-01 | -2.7559E+00 | 9.1415E-01 | -5.3813E+00 | 0 | 0 | 0 |
| 4 | -37.453 | -2.0774E+00 | -3.7878E+00 | -4.1628E+00 | 2.2081E+02 | -4.327E+02 | 0 | 0 |
| 5 | 23.076 | -8.0543E-01 | -3.6426E+00 | 1.0666E+01 | 0 | 0 | 0 | 0 |
| 6 | 21.861 | 1.4367E+00 | -7.6289E+00 | 7.0876E+01 | -4.3304E+02 | 1.3536E+03 | -1.9152E+03 | 6.4819E+02 |
| 7 | -4.2371 | -1.0932E+00 | 3.4222E+00 | 1.6547E+01 | -4.9139E+01 | -2.9061E+01 | 1.8355E+02 | -1.4039E+02 |
| 8 | -10.968 | -2.131E+00 | 7.8637E+00 | -1.797E+01 | 2.7942E+01 | -2.7634E+01 | 1.5451E+01 | -3.6964E+00 |
| 9 | -5.4808 | -1.2323E+00 | 3.74E+00 | -8.4664E+00 | 1.2799E+01 | -1.2172E+01 | 6.4477E+00 | -1.4219E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.62 | mm | 0.00648 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.81 | mm | 0.0145 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.19 | mm | 0.0255 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.71 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.76 | mm | 0.00608 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
