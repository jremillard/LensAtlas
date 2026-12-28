# Miniature camera lens, 2 elements, 1.89 mm, f/3

- lens: US8373937B2/embodiment-3
- source: US8373937B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.89
- f_number: 3
- half_field_deg: 31.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Miniaturized optical lens
system". It has 2 elements and 4 aspheric surfaces. The focal length is 1.89 mm at f/3, with a half
field of 31.9 degrees.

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
- Half field: 31.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.104 | air | stop |
| 2 | 0.497 | 0.335 | 1.53 / 55.8 | element 1, asphere |
| 3 | 1.04105 | 0.292 | air | asphere |
| 4 | -1.14293 | 0.717 | 1.583 / 30.2 | element 2, asphere |
| 5 | -1.58826 | 0.3 | air | asphere |
| 6 | infinity | 0.3 | 1.517 / 64.2 |  |
| 7 | infinity | 0.255 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0213205 | -1.35579E-01 | 5.83765E+00 | -1.2161E+01 | -2.46772E+02 | 2.68401E+03 | -5.72799E+03 | 4.52619E+03 |
| 3 | 9.01904 | 6.43032E-01 | -1.93627E+01 | 2.4455E+02 | -6.44429E+02 | -9.37903E+03 | 4.97092E+04 | -4.01151E+03 |
| 4 | 9.55693 | 2.57182E-01 | -3.5789E+01 | 4.0037E+02 | -1.37003E+03 | -1.00493E+04 | 5.16904E+04 | -4.69971E+04 |
| 5 | 0.868756 | -3.80804E-01 | 4.57065E+00 | -4.39616E+01 | 1.94162E+02 | -4.52091E+02 | 5.3268E+02 | -2.53281E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.89 | mm | 0.00756 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.48 | mm | 0.0118 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.18 | mm | 0.137 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
