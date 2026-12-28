# Miniature camera lens, 4 elements, 2.29 mm, f/2.5

- lens: US8908291B1/embodiment-5
- source: US8908291B1
- example: Embodiment 5, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.29
- f_number: 2.5
- half_field_deg: 44.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Optical lens system". It has 4
elements and 8 aspheric surfaces. The focal length is 2.29 mm at f/2.5, with a half field of 44.7
degrees.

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
- Half field: 44.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.08 | air | stop |
| 2 | 1.3 | 0.46 | 1.515 / 56 | element 1, asphere |
| 3 | 60 | 0.26 | air | asphere |
| 4 | -3.58 | 0.25 | 1.642 / 22 | element 2, asphere |
| 5 | 7.77 | 0.08 | air | asphere |
| 6 | -5.19 | 0.72 | 1.544 / 56 | element 3, asphere |
| 7 | -0.57 | 0.2 | air | asphere |
| 8 | -24.57 | 0.25 | 1.515 / 57 | element 4, asphere |
| 9 | 0.67 | 0.27 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64 |  |
| 11 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -6.52568 | 3.38E-01 | -9.228E-01 | 1.7896E+00 | -3.0481E+00 | -7.6957E+00 | 1.49845E+01 |
| 3 | 99 | -3.42E-01 | -3.468E-01 | -3.6859E+00 | 2.8536E+01 | -1.166518E+02 | 1.662789E+02 |
| 4 | 10.68248 | -9.005E-01 | 6.795E-01 | -6.2439E+00 | 1.84839E+01 | -2.47615E+01 | 3.34983E+01 |
| 5 | 77.39232 | -6.998E-01 | 1.1302E+00 | -9.404E-01 | 1.614E-01 | 1.0407E+00 | -5.358E-01 |
| 6 | 37.9639 | -3.132E-01 | 1.0288E+00 | 8.39E-02 | -2.7897E+00 | 3.3859E+00 | -1.1955E+00 |
| 7 | -2.8507 | -3.105E-01 | 2.88E-01 | -2.456E-01 | 6.18E-01 | -3.46E-01 | -2.21E-02 |
| 8 | -6.3455 | -1.112E-01 | -2.66E-02 | 7.4E-03 | 2.6E-02 | -8.8E-03 | 1E-04 |
| 9 | -5.646 | -1.62E-01 | 1.046E-01 | -6.49E-02 | 2.28E-02 | -4.1E-03 | 3E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.29 | mm | 0.00916 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.58 | mm | 0.0206 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.78 | mm | 0.0302 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.11 | mm | 0.00888 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.26 | mm | 0.0101 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
