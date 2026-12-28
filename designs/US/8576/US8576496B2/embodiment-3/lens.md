# Miniature camera lens, 2 elements, 2.66 mm, f/2.8

- lens: US8576496B2/embodiment-3
- source: US8576496B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.66
- f_number: 2.8
- half_field_deg: 32.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Imaging lens system". It has 2
elements and 4 aspheric surfaces. The focal length is 2.66 mm at f/2.8, with a half field of 32.7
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
- Half field: 32.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.035 | air | stop |
| 2 | 1.419 | 0.969 | 1.53 / 55.8 | element 1, asphere |
| 3 | -5.019 | 0.531 | air | asphere |
| 4 | -23.855 | 0.969 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.656 | 0.3 | air | asphere |
| 6 | infinity | 0.2 | 1.517 / 64.2 |  |
| 7 | infinity | 0.319 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.94314 | -2.1873E-01 | 2.0201E+00 | -1.1907E+01 | 3.4829E+01 | -4.4782E+01 | 0 |
| 3 | 9 | -2.8455E-01 | 2.74E-01 | -1.6869E+00 | 2.3206E+00 | -1.5103E+00 | 0 |
| 4 | -1 | -5.1751E-01 | -1.2069E+00 | 9.8236E+00 | -4.6053E+01 | 9.7114E+01 | -8.8882E+01 |
| 5 | -3.5363 | -2.2062E-01 | 1.6812E-01 | -1.8745E-01 | 1.3442E-01 | -5.6192E-02 | 9.8826E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.66 | mm | 0.0106 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.2 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.63 | mm | 0.029 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
