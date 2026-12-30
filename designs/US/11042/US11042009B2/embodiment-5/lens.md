# Miniature camera lens, 6 elements, 3.67 mm, f/2.3

- lens: US11042009B2/embodiment-5
- source: US11042009B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.67
- f_number: 2.3
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.67 mm at f/2.3, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.13 | air | stop |
| 2 | 1.882 | 0.492 | 1.535 / 56.3 | element 1, asphere |
| 3 | -6.612 | 0.052 | air | asphere |
| 4 | 6.962 | 0.22 | 1.614 / 25.6 | element 2, asphere |
| 5 | 2.018 | 0.576 | air | asphere |
| 6 | 31.947 | 0.278 | 1.535 / 56.3 | element 3, asphere |
| 7 | -3.207 | 0.174 | air | asphere |
| 8 | -1.119 | 0.521 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.391 | 0.068 | air | asphere |
| 10 | -9.701 | 0.3 | 1.535 / 56.3 | element 5, asphere |
| 11 | -312.5 | 0.098 | air | asphere |
| 12 | 1.437 | 0.789 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.195 | 0.6 | air | asphere |
| 14 | infinity | 0.145 | 1.517 / 64.2 |  |
| 15 | infinity | 0.539 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.73824 | -2.9869E-02 | -5.1558E-03 | -1.0234E-01 | 9.3468E-02 | -3.8137E-02 | -1.5258E-01 | 0 |
| 3 | -1 | -1.8948E-02 | -1.34E-03 | -4.1954E-02 | -2.1518E-01 | 1.3033E-01 | -2.6303E-02 | 0 |
| 4 | -1 | -1.1516E-01 | 1.5103E-01 | -3.7101E-02 | -3.49E-01 | 2.2739E-01 | 6.8536E-02 | 0 |
| 5 | -5.6154 | -3.8675E-02 | 8.3619E-02 | 4.9392E-02 | -2.6627E-01 | 1.9755E-01 | -4.4335E-02 | 0 |
| 6 | -1 | -7.5992E-02 | -1.5095E-01 | 3.1091E-01 | -6.3246E-01 | 4.9802E-01 | -1.0436E-01 | -3.3612E-02 |
| 7 | 1 | 3.3774E-02 | -1.1879E-01 | 2.0304E-01 | -3.1808E-01 | 2.2008E-01 | -5.5818E-02 | 6.9569E-03 |
| 8 | -4.7279 | -4.8791E-02 | 1.1697E-01 | -3.9901E-02 | 5.4138E-03 | -8.4307E-04 | 2.7953E-04 | 0 |
| 9 | -1.3153 | -3.802E-02 | 1.0799E-01 | -1.5032E-01 | 1.3238E-01 | -5.7622E-02 | 1.2026E-02 | -9.1173E-04 |
| 10 | -20 | -1.0999E-02 | -1.5761E-02 | 7.8413E-03 | -1.9677E-03 | 4.3471E-04 | -1.259E-04 | 0 |
| 11 | 1.8346 | -4.9626E-03 | -1.7298E-02 | 1.0048E-02 | -2.8627E-03 | 5.779E-04 | -7.8221E-05 | 3.8207E-06 |
| 12 | -6.1839 | -5.1118E-02 | -1.5288E-02 | 1.1871E-02 | -2.528E-03 | 2.4092E-04 | -9.0655E-06 | 1.6611E-08 |
| 13 | -3.7977 | -4.9537E-02 | 7.7175E-03 | -6.2528E-04 | -9.4533E-05 | 2.8745E-05 | -3.1333E-06 | 1.4484E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67 | mm | 0.0147 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.8 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.71 | mm | 0.0377 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.47 | mm | 0.0438 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -32.37 | mm | 0.259 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -18.73 | mm | 0.15 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 96.41 | mm | 0.771 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A16 of surfaces 4, 6, 8, 9, 10,
  11, 12, 13 are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element6` (calculated 97.2843): printed 96.41 for a weak element is
  sensitive to rounding (table 97.28).
