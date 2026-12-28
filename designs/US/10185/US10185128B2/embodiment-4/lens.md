# Miniature camera lens, 5 elements, 2.95 mm, f/1.8

- lens: US10185128B2/embodiment-4
- source: US10185128B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.95
- f_number: 1.8
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical photographing lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.95 mm at f/1.8, with a half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.271 | air | stop |
| 2 | 1.324 | 0.471 | 1.545 / 56.1 | element 1, asphere |
| 3 | 6.099 | 0.038 | air | asphere |
| 4 | 3.899 | 0.22 | 1.661 / 20.3 | element 2, asphere |
| 5 | 2.607 | 0.172 | air | asphere |
| 6 | infinity | 0.187 | air |  |
| 7 | 10.848 | 0.269 | 1.661 / 20.3 | element 3, asphere |
| 8 | 4.833 | 0.11 | air | asphere |
| 9 | -3.733 | 0.89 | 1.544 / 56 | element 4, asphere |
| 10 | -0.691 | 0.036 | air | asphere |
| 11 | -200 | 0.513 | 1.544 / 56 | element 5, asphere |
| 12 | 0.8 | 0.5 | air | asphere |
| 13 | infinity | 0.15 | 1.517 / 64.2 |  |
| 14 | infinity | 0.398 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.0662 | 1.8993E-01 | 1.3195E-01 | -9.3714E-01 | 2.181E+00 | -2.3087E+00 | 8.2003E-01 | 0 |
| 3 | -62.771 | -4.4225E-01 | 1.744E+00 | -3.7793E+00 | 5.5585E+00 | -5.8281E+00 | 2.9299E+00 | 0 |
| 4 | -90 | -4.0415E-01 | 1.6196E+00 | -2.8494E+00 | 2.9906E+00 | -2.5467E+00 | 1.6149E+00 | 0 |
| 5 | -5.8708 | -2.2075E-01 | 5.9354E-01 | -4.1414E-01 | -1.1132E+00 | 2.0355E+00 | -6.9866E-01 | 0 |
| 7 | -6.1103 | -3.8377E-01 | -9.0243E-01 | 4.8341E+00 | -1.4518E+01 | 2.0208E+01 | -1.0151E+01 | 0 |
| 8 | -30.07 | -1.7486E-01 | -5.8976E-01 | 2.099E+00 | -3.7898E+00 | 3.6282E+00 | -1.2867E+00 | 0 |
| 9 | -64.49 | -1.4856E-02 | -2.8799E-01 | 8.9285E-01 | -1.0629E+00 | 6.9612E-01 | -2.1341E-01 | 0 |
| 10 | -4.3817 | -4.43E-01 | 9.3489E-01 | -1.6171E+00 | 1.807E+00 | -1.0383E+00 | 2.8153E-01 | -2.8402E-02 |
| 11 | -90 | -1.6249E-01 | -1.4785E-02 | 8.5219E-02 | -3.7124E-02 | 6.1439E-03 | -3.2412E-04 | -8.1583E-06 |
| 12 | -6.6464 | -1.447E-01 | 9.1027E-02 | -5.1609E-02 | 2.0098E-02 | -4.9186E-03 | 6.6483E-04 | -3.7141E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.95 | mm | 0.0118 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.77 | mm | 0.102 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -13.44 | mm | 0.108 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.41 | mm | 0.0113 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.46 | mm | 0.0117 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
