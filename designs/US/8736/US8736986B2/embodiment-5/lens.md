# Miniature camera lens, 2 elements, 3.11 mm, f/3

- lens: US8736986B2/embodiment-5
- source: US8736986B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.11
- f_number: 3
- half_field_deg: 26.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens assembly".
It has 2 elements and 4 aspheric surfaces. The focal length is 3.11 mm at f/3, with a half field of
26.5 degrees.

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
- Half field: 26.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.178 | 0.57 | 1.592 / 68.4 | element 1, asphere |
| 2 | -13.147 | 0.1 | air | asphere |
| 3 | infinity | 0.772 | air | stop |
| 4 | 5.613 | 1.258 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.431 | 0.45 | air | asphere |
| 6 | infinity | 0.2 | 1.517 / 64.2 |  |
| 7 | infinity | 0.456 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.4638 | -3.8849E-02 | -1.3785E-01 | -3.1973E-01 | 7.0074E-01 | -9.3034E-01 | 4.0173E-01 | 0 |
| 2 | -82.608 | -2.229E-01 | -9.2221E-02 | -6.4812E-01 | 3.2215E+00 | -4.0775E+00 | -2.6564E-06 | 0 |
| 4 | 47.616 | -2.3509E-01 | 4.4553E-02 | -1.0146E+00 | 2.6667E+00 | -4.1085E+00 | 1.6653E+00 | 0 |
| 5 | -2.3639 | -3.5376E-02 | -7.7705E-02 | 7.2255E-02 | -5.0322E-02 | 1.8638E-02 | -3.2791E-03 | 1.4621E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.11 | mm | 0.0124 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.2 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.94 | mm | 0.144 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
