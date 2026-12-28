# Miniature camera lens, 3 elements, 2 mm, f/2.85

- lens: US8879169B2/embodiment-8
- source: US8879169B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- f_number: 2.85
- half_field_deg: 33.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 3 elements and 6 aspheric surfaces. The focal length is 2 mm at f/2.85, with a half field of
33.1 degrees.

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
- Half field: 33.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.031 | air | stop |
| 2 | 0.792 | 0.65 | 1.53 / 55.8 | element 1, asphere |
| 3 | 57.077 | 0.13 | air | asphere |
| 4 | -0.794 | 0.206 | 1.633 / 23.4 | element 2, asphere |
| 5 | -1.429 | 0.03 | air | asphere |
| 6 | 1.482 | 0.65 | 1.544 / 55.9 | element 3, asphere |
| 7 | 1.172 | 0.2 | air | asphere |
| 8 | infinity | 0.145 | 1.517 / 64.2 |  |
| 9 | infinity | 0.05 | air |  |
| 10 | infinity | 0.4 | 1.517 / 64.2 |  |
| 11 | infinity | 0.057 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -13.054 | 2.9823E+00 | -1.7791E+01 | 7.9989E+01 | -1.4659E+02 | -7.8028E+01 | 0 |
| 3 | 50 | 9.5165E-01 | -1.2035E+01 | 8.7453E+01 | -5.0239E+02 | 8.0294E+02 | 0 |
| 4 | -0.29843 | 3.973E+00 | -2.4227E+01 | 1.2119E+02 | -4.5802E+02 | 1.506E+02 | 0 |
| 5 | 0.83553 | 9.5886E-01 | 8.4915E+00 | -4.2504E+01 | 7.4247E+01 | -3.7314E+01 | 0 |
| 6 | -76.482 | -6.8174E-01 | 2.4067E+00 | -3.4505E+00 | 4.2085E-01 | 4.8911E+00 | -3.9323E+00 |
| 7 | -11.844 | -2.6805E-01 | 2.6534E-01 | -1.7624E-01 | -6.4001E-02 | 1.3671E-01 | -6.3735E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.51 | mm | 0.0121 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.24 | mm | 0.0259 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -39.72 | mm | 0.318 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
