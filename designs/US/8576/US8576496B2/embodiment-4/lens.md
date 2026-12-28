# Miniature camera lens, 2 elements, 2.73 mm, f/2.57

- lens: US8576496B2/embodiment-4
- source: US8576496B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.73
- f_number: 2.57
- half_field_deg: 30.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Imaging lens system". It has 2
elements and 4 aspheric surfaces. The focal length is 2.73 mm at f/2.57, with a half field of 30.9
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
- Half field: 30.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.046 | air | stop |
| 2 | 1.562 | 1.072 | 1.632 / 63.8 | element 1, asphere |
| 3 | -14.055 | 0.522 | air | asphere |
| 4 | -22.458 | 0.938 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.931 | 0.3 | air | asphere |
| 6 | infinity | 0.3 | 1.517 / 64.2 |  |
| 7 | infinity | 0.275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.13991 | -1.8472E-01 | 1.8226E+00 | -1.1998E+01 | 3.7215E+01 | -4.4782E+01 | 0 |
| 3 | -10.286 | -1.9108E-01 | -1.6319E-02 | -9.7195E-01 | 1.8261E+00 | -1.4591E+00 | 0 |
| 4 | -1 | -4.474E-01 | -1.698E+00 | 1.1432E+01 | -4.7935E+01 | 9.632E+01 | -8.8882E+01 |
| 5 | -4.4192 | -2.2656E-01 | 1.7233E-01 | -1.8424E-01 | 1.2943E-01 | -5.7653E-02 | 1.1441E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.73 | mm | 0.0109 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.28 | mm | 0.0182 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.99 | mm | 0.0319 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
