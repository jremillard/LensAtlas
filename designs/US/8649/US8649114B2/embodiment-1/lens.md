# Miniature camera lens, 3 elements, 3.53 mm, f/2.78

- lens: US8649114B2/embodiment-1
- source: US8649114B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.53
- f_number: 2.78
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Imaging optical lens system".
It has 3 elements and 6 aspheric surfaces. The focal length is 3.53 mm at f/2.78, with a half field
of 31.5 degrees.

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
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.099 | air | stop |
| 2 | 1.293 | 0.733 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.341 | 0.208 | air | asphere |
| 4 | 2.138 | 0.3 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.726 | 0.418 | air | asphere |
| 6 | -100 | 1.485 | 1.544 / 55.9 | element 3, asphere |
| 7 | 6.311 | 0.3 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.356 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.46086 | -1.5999E-02 | 6.2053E-02 | -2.7803E-01 | 5.2379E-01 | -5.7888E-01 | -5.6824E-01 |
| 3 | -17.17 | -1.7437E-01 | -3.7469E-02 | -5.2299E-01 | -8.9667E-02 | 5.3004E-01 | -3.7201E-01 |
| 4 | -19.62 | -7.9162E-02 | -8.7437E-03 | -1.0876E+00 | 7.6353E-01 | -2.8875E-01 | -2.0166E+00 |
| 5 | -11.187 | 1.0484E-01 | 6.7745E-02 | -2.6934E-01 | 1.7933E-01 | 1.3032E-01 | -1.2127E-01 |
| 6 | -1 | -1.824E-01 | 6.9256E-02 | 3.502E-03 | 7.4167E-03 | 3.3846E-03 | 6.5577E-04 |
| 7 | 1.5877 | -6.7029E-02 | 9.1321E-03 | -3.8509E-03 | 5.9023E-04 | 6.5978E-05 | -3.7101E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.53 | mm | 0.0141 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.12 | mm | 0.025 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -19.55 | mm | 0.156 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.86 | mm | 0.0869 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
