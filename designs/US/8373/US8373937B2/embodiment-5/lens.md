# Miniature camera lens, 2 elements, 2.98 mm, f/2.85

- lens: US8373937B2/embodiment-5
- source: US8373937B2
- example: Embodiment 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.98
- f_number: 2.85
- half_field_deg: 26.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Miniaturized optical lens
system". It has 2 elements and 4 aspheric surfaces. The focal length is 2.98 mm at f/2.85, with a
half field of 26.1 degrees.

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
- Half field: 26.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.85548 | 0.684 | 1.543 / 56.5 | element 1, asphere |
| 2 | 1.95494 | 0.093 | air | asphere |
| 3 | infinity | 0.52 | air | stop |
| 4 | -1.93634 | 0.9 | 1.632 / 23.4 | element 2, asphere |
| 5 | -3.8148 | 0.33 | air | asphere |
| 6 | infinity | 0.3 | 1.517 / 64.2 |  |
| 7 | infinity | 0.347 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.22685 | 1.95825E-01 | 3.04279E-01 | -1.90985E-02 | -8.31666E-01 | 2.1603E+00 | 0 |
| 2 | -35.5759 | 6.47511E-01 | -1.472E+00 | 6.43013E+00 | -1.35214E+01 | 2.57298E+01 | 0 |
| 4 | -9.60858 | -6.45558E-01 | -2.13476E-01 | -1.62519E+01 | 1.00677E+02 | -2.27533E+02 | 0 |
| 5 | -15.8493 | -2.4501E-01 | 2.65305E-01 | -5.02538E-01 | 1.56351E-01 | 2.37133E-01 | -1.73812E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.98 | mm | 0.0119 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.64 | mm | 0.0611 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
