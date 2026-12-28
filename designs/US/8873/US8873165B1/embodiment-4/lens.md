# Miniature camera lens, 5 elements, 3.7 mm, f/2.05

- lens: US8873165B1/embodiment-4
- source: US8873165B1
- example: Embodiment 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 2.05
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Optical lens system". It has 5
elements and 10 aspheric surfaces. The focal length is 3.7 mm at f/2.05, with a half field of 38.6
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
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9 | 0.5 | 1.544 / 55.9 | element 1, stop, asphere |
| 2 | -7.41 | 0.1 | air | asphere |
| 3 | 6.95 | 0.25 | 1.632 / 23.4 | element 2, asphere |
| 4 | 1.74 | 0.29 | air | asphere |
| 5 | 4.5 | 0.49 | 1.544 / 55.9 | element 3, asphere |
| 6 | -24.67 | 0.49 | air | asphere |
| 7 | -2.13 | 0.5 | 1.535 / 55.5 | element 4, asphere |
| 8 | -0.99 | 0.29 | air | asphere |
| 9 | -27.28 | 0.57 | 1.515 / 57.2 | element 5, asphere |
| 10 | 1.26 | 0.26 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.62 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.2 | 4.04E-02 | 1.59E-02 | -6.61E-02 | 6.56E-02 | -2.71E-02 | -4.97E-03 | 0 |
| 2 | -36.2 | 5.58E-02 | -2.51E-02 | -1.37E-02 | -1.06E-02 | 5.12E-03 | 3.52E-03 | 0 |
| 3 | 14.5 | -2.88E-02 | 1.05E-01 | -9.19E-02 | -3.6E-02 | 4.94E-02 | -4.78E-04 | 0 |
| 4 | -7.72 | 3.53E-02 | 6.75E-02 | -5.67E-02 | -2.52E-03 | 1.17E-02 | 2.22E-03 | 0 |
| 5 | 5.44 | -8.01E-02 | 1.77E-02 | -3.32E-02 | 4.88E-02 | 1.19E-02 | -1.28E-02 | 0 |
| 6 | 40 | -3.95E-02 | -1.39E-02 | -2.24E-02 | -1.22E-02 | 2.59E-02 | 5.8E-04 | 0 |
| 7 | 1.87 | 6.37E-02 | 1.99E-02 | -2.27E-02 | 1.94E-03 | 5.01E-03 | -3.65E-03 | 3.29E-03 |
| 8 | -3.13 | -6.02E-02 | 6.03E-02 | -1.27E-02 | 9.2E-04 | 9.71E-04 | -1.22E-04 | -1.28E-04 |
| 9 | 50 | -7.5E-02 | 2.82E-03 | 6.34E-03 | 1.19E-04 | -1.24E-03 | 3.84E-05 | 1.49E-04 |
| 10 | -7.51 | -6.75E-02 | 2.17E-02 | -6.58E-03 | 1.19E-03 | -8.15E-05 | -2.35E-05 | 6.13E-06 |

| surface | A18 |
|---|---|
| 1 | 0 |
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | -2.54E-05 |
| 10 | -4.5E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.84 | mm | 0.0227 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.74 | mm | 0.0299 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.04 | mm | 0.0563 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.02 | mm | 0.0242 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.33 | mm | 0.0186 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
