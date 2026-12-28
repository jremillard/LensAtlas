# Camera lens, 2 elements, 2.79 mm, f/2.87

- lens: US8576496B2/embodiment-1
- source: US8576496B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.79
- f_number: 2.87
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Largan Precision Co., Ltd from the patent "Imaging lens system". It has 2 elements
and 4 aspheric surfaces. The focal length is 2.79 mm at f/2.87, with a half field of 31.7 degrees.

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
- Half field: 31.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.069 | air | stop |
| 2 | 1.34 | 0.655 | 1.544 / 55.9 | element 1, asphere |
| 3 | -13.281 | 0.699 | air | asphere |
| 4 | -6.681 | 1.08 | 1.64 / 23.3 | element 2, asphere |
| 5 | 5.3832 | 0.125 | air | asphere |
| 6 | infinity | 0.2 | 1.517 / 64.2 |  |
| 7 | infinity | 0.1 | air |  |
| 8 | infinity | 0.4 | 1.517 / 64.2 |  |
| 9 | infinity | 0.138 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.11591 | -1.6308E-01 | 1.427E+00 | -1.1228E+01 | 3.8473E+01 | -5.2707E+01 | 0 |
| 3 | 69.423 | -1.4275E-01 | -2.2112E-01 | -4.6808E-01 | 1.01E+00 | -1.8597E+00 | 0 |
| 4 | 90 | -3.4817E-01 | -8.109E-01 | 8.3358E+00 | -4.692E+01 | 1.1271E+02 | -1.0848E+02 |
| 5 | -30.585 | -1.1441E-01 | 1.0362E-01 | -1.9161E-01 | 1.6215E-01 | -6.9475E-02 | 1.1739E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.0112 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.27 | mm | 0.0182 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
