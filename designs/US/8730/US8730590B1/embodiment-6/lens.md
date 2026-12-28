# Miniature camera lens, 4 elements, 2.19 mm, f/2.2

- lens: US8730590B1/embodiment-6
- source: US8730590B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.19
- f_number: 2.2
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.19 mm at f/2.2, with a half field
of 38.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.061 | 0.581 | 1.572 / 58 | element 1, asphere |
| 2 | 2.017 | 0.114 | air | asphere |
| 3 | infinity | 0.187 | air | stop |
| 4 | -4.834 | 0.367 | 1.572 / 58 | element 2, asphere |
| 5 | -3.88 | 0.126 | air | asphere |
| 6 | -1.136 | 0.498 | 1.572 / 58 | element 3, asphere |
| 7 | -1.009 | 0.05 | air | asphere |
| 8 | 0.941 | 0.489 | 1.535 / 56.3 | element 4, asphere |
| 9 | 0.825 | 0.5 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.175 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.4696 | 2.9798E-01 | 5.6312E-02 | 2.2565E-02 | 2.1895E-01 | 9.1497E-02 | 0 | 0 |
| 2 | -3.7219 | 1.6205E-01 | -1.7049E-01 | 2.0773E+00 | -1.0781E+01 | 1.5518E+01 | 0 | 0 |
| 4 | 0.85383 | -5.0798E-01 | 1.4106E-01 | -8.5905E+00 | 4.4007E+01 | -1.2344E+02 | 0 | 0 |
| 5 | 3 | -6.0171E-02 | -1.2535E+00 | 1.8543E+00 | -1.5774E+00 | -1.9845E-01 | 0 | 0 |
| 6 | -16.097 | -3.9196E-01 | 7.7993E-02 | -2.3199E+00 | 6.807E+00 | -4.5081E+00 | 0 | 0 |
| 7 | -0.053463 | -7.5108E-02 | -1.944E-01 | 5.7091E-01 | -4.8568E-01 | 4.3017E-01 | 0 | 0 |
| 8 | -6.0677 | -3.1835E-03 | -9.3058E-01 | 1.7955E+00 | -1.7219E+00 | 9.3013E-01 | -2.7054E-01 | 3.3074E-02 |
| 9 | -0.99395 | -5.1347E-01 | 1.3649E-01 | 1.6326E-01 | -2.1285E-01 | 1.0482E-01 | -2.4523E-02 | 2.2411E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.19 | mm | 0.00876 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.2 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 30.16 | mm | 0.241 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.5 | mm | 0.052 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 26.74 | mm | 0.214 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
