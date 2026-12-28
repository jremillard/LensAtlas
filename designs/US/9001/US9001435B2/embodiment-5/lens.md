# Miniature camera lens, 5 elements, 3.79 mm, f/2

- lens: US9001435B2/embodiment-5
- source: US9001435B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.79
- f_number: 2
- half_field_deg: 36.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.79 mm at f/2, with a half
field of 36.6 degrees.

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
- Half field: 36.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.376 | air | stop |
| 2 | 1.367 | 0.597 | 1.535 / 55.7 | element 1, asphere |
| 3 | -18.828 | 0.03 | air | asphere |
| 4 | 116.438 | 0.22 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.079 | 0.511 | air | asphere |
| 6 | -5.811 | 0.335 | 1.639 / 23.5 | element 3, asphere |
| 7 | -9.103 | 0.379 | air | asphere |
| 8 | 14.801 | 0.337 | 1.639 / 23.5 | element 4, asphere |
| 9 | 21.959 | 0.198 | air | asphere |
| 10 | 1.971 | 0.817 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.394 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.251 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.18917 | -2.6097E-02 | 1.2699E-01 | -3.7024E-01 | 5.4628E-01 | -3.8745E-01 | 8.2517E-02 | 0 |
| 3 | -1 | 4.641E-02 | -2.7167E-01 | 1.1666E+00 | -2.2716E+00 | 2.0035E+00 | -6.5254E-01 | 0 |
| 4 | -1 | -2.206E-02 | -5.9418E-02 | 7.6482E-01 | -1.8514E+00 | 1.8948E+00 | -6.5372E-01 | 0 |
| 5 | -8.0702 | -8.9664E-03 | 1.2916E-01 | -7.7226E-02 | 8.391E-03 | -5.4836E-02 | 3.0151E-01 | 0 |
| 6 | -11.484 | -1.7457E-01 | -2.6042E-01 | -1.4726E-01 | 3.1432E+00 | -8.6956E+00 | 1.0111E+01 | -4.1663E+00 |
| 7 | 3.6598 | -1.438E-01 | -4.3923E-02 | -8.4805E-01 | 3.043E+00 | -4.5432E+00 | 3.2944E+00 | -9.0181E-01 |
| 8 | 2.1651 | 3.1894E-01 | -7.5176E-01 | 8.0517E-01 | -6.2668E-01 | 2.7403E-01 | -5.3653E-02 | 3.166E-03 |
| 9 | -29.998 | 1.6198E-01 | -2.426E-01 | 1.3598E-01 | -5.9103E-02 | 2.0643E-02 | -4.1837E-03 | 3.293E-04 |
| 10 | -1.5466 | -3.808E-01 | 2.5417E-01 | -1.0154E-01 | 2.6066E-02 | -4.1711E-03 | 3.7801E-04 | -1.4856E-05 |
| 11 | -4.5032 | -1.7311E-01 | 1.0904E-01 | -5.4546E-02 | 1.7596E-02 | -3.3626E-03 | 3.421E-04 | -1.4209E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.79 | mm | 0.0152 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.41 | mm | 0.0193 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.95 | mm | 0.0396 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -26.18 | mm | 0.209 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 69.77 | mm | 0.558 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -17.59 | mm | 0.141 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
