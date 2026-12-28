# Miniature camera lens, 2 elements, 2.71 mm, f/2.57

- lens: US8576496B2/embodiment-7
- source: US8576496B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.71
- f_number: 2.57
- half_field_deg: 31.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Imaging lens system". It has 2
elements and 4 aspheric surfaces. The focal length is 2.71 mm at f/2.57, with a half field of 31.4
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
- Half field: 31.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.036 | air | stop |
| 2 | 1.702 | 1.039 | 1.632 / 63.8 | element 1, asphere |
| 3 | -8.265 | 0.598 | air | asphere |
| 4 | -100 | 0.893 | 1.65 / 21.4 | element 2, asphere |
| 5 | 3.071 | 0.25 | air | asphere |
| 6 | infinity | 0.3 | 1.517 / 64.2 |  |
| 7 | infinity | 0.321 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.27697 | -2.0635E-01 | 2.0389E+00 | -1.3263E+01 | 3.9149E+01 | -4.4747E+01 | 0 |
| 3 | -30 | -2.0594E-01 | 2.0228E-01 | -1.4088E+00 | 2.3501E+00 | -1.6112E+00 | 0 |
| 4 | -1 | -3.0661E-01 | -2.0584E+00 | 1.2897E+01 | -4.804E+01 | 8.6375E+01 | -6.6689E+01 |
| 5 | 1.7171 | -2.2583E-01 | 1.5342E-01 | -1.8963E-01 | 1.3839E-01 | -5.8256E-02 | 1.0472E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.71 | mm | 0.0108 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.33 | mm | 0.0186 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.57 | mm | 0.0366 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
