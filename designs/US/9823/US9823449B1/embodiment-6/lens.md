# Miniature camera lens, 5 elements, 6.17 mm, f/2.8

- lens: US9823449B1/embodiment-6
- source: US9823449B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.17
- f_number: 2.8
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Optical telephoto imaging lens".
It has 5 elements and 10 aspheric surfaces. The focal length is 6.17 mm at f/2.8, with a half field
of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.36 | 1 | 1.515 / 57 | element 1, asphere |
| 2 | -4.36 | 0.07 | air | asphere |
| 3 | -4.99 | 0.23 | 1.615 / 25 | element 2, asphere |
| 4 | 3.08 | 0.28 | air | asphere |
| 5 | infinity | 0.67 | air | stop |
| 6 | -15.46 | 0.23 | 1.545 / 56 | element 3, asphere |
| 7 | 5.92 | 0.88 | air | asphere |
| 8 | -4.27 | 0.25 | 1.545 / 56 | element 4, asphere |
| 9 | 13.07 | 0.14 | air | asphere |
| 10 | -14.18 | 0.7 | 1.633 / 23 | element 5, asphere |
| 11 | -5.89 | 0.27 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.53027 | 2.3168E-02 | 9.7605E-03 | 5.8968E-03 | -6.2152E-04 | 9.4988E-04 | 9.0986E-04 | 0 |
| 2 | 8.0465 | 1.0322E-01 | -5.7069E-02 | 4.8944E-02 | -2.756E-02 | 7.9354E-03 | 0 | 0 |
| 3 | -3.6678 | 3.915E-02 | 1.4266E-02 | -1.5322E-02 | 8.9285E-03 | 5.1371E-04 | 0 | 0 |
| 4 | -10 | 3.6327E-02 | 8.9778E-02 | 3.9098E-02 | -1.4717E-01 | 2.3847E-01 | -9.3671E-03 | 0 |
| 6 | 25 | -2.1361E-01 | 1.4456E-01 | -1.5225E-01 | 9.3494E-02 | -1.3986E-02 | -7.6876E-02 | 0 |
| 7 | -7.6578 | -1.0391E-01 | 1.8067E-01 | -1.2057E-01 | 1.2679E-01 | -1.0262E-01 | 2.7658E-02 | 0 |
| 8 | -5.3862 | -7.9725E-02 | -9.3381E-02 | 1.7037E-01 | -1.0828E-01 | 3.2398E-02 | -3.7342E-03 | 0 |
| 9 | 49.983 | -2.5713E-02 | -8.2627E-02 | 9.5184E-02 | -5.7498E-02 | 1.72E-02 | -2.3202E-03 | 4.1588E-05 |
| 10 | -30 | 7.5982E-03 | -3.4906E-03 | 2.502E-04 | -6.6709E-04 | 1.0687E-04 | 7.1233E-06 | 0 |
| 11 | -20 | -8.2762E-02 | 2.9827E-02 | -6.8419E-03 | 1.2634E-03 | -2.1925E-04 | 1.6693E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.17 | mm | 0.0247 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.14 | mm | 0.0171 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.07 | mm | 0.0246 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.84 | mm | 0.0627 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.88 | mm | 0.047 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 15.43 | mm | 0.123 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
