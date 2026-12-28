# Miniature camera lens, 5 elements, 3.7 mm, f/2

- lens: US8873165B1/embodiment-5
- source: US8873165B1
- example: Embodiment 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 2
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Optical lens system". It has 5
elements and 10 aspheric surfaces. The focal length is 3.7 mm at f/2, with a half field of 38.4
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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.71 | 0.58 | 1.544 / 55.9 | element 1, stop, asphere |
| 2 | -8.03 | 0.07 | air | asphere |
| 3 | 7.45 | 0.25 | 1.632 / 23.4 | element 2, asphere |
| 4 | 1.88 | 0.36 | air | asphere |
| 5 | 7.95 | 0.48 | 1.544 / 55.9 | element 3, asphere |
| 6 | -35 | 0.36 | air | asphere |
| 7 | -2.13 | 0.53 | 1.535 / 55.5 | element 4, asphere |
| 8 | -0.95 | 0.15 | air | asphere |
| 9 | -50 | 0.69 | 1.515 / 57.2 | element 5, asphere |
| 10 | 1.19 | 0.28 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.62 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.25 | 4.69E-02 | 1.06E-02 | -6.85E-02 | 7.13E-02 | -2.65E-02 | -3.07E-02 | 0 |
| 2 | 20.3 | 5.36E-02 | -3.69E-02 | -3.36E-02 | -1.97E-02 | 5.37E-03 | -4.9E-04 | 0 |
| 3 | 2.57 | -3.09E-02 | 9.45E-02 | -1.01E-01 | -4.47E-02 | 5.11E-02 | 1.49E-02 | 0 |
| 4 | -7.86 | 4.61E-02 | 7.52E-02 | -5.34E-02 | -3.12E-04 | 1.4E-02 | 6.2E-03 | 0 |
| 5 | 2.02 | -8.05E-02 | 2.27E-02 | -3.03E-02 | 5.08E-02 | 1.28E-02 | -1.42E-02 | 0 |
| 6 | -40 | -5.25E-02 | -8.14E-04 | -2.25E-02 | -1.35E-02 | 2.53E-02 | 1.5E-05 | 0 |
| 7 | 1.95 | 6.43E-02 | 1.59E-02 | -2.66E-02 | 1.34E-03 | 5.33E-03 | -3.39E-03 | 3.73E-03 |
| 8 | -3.16 | -6.98E-02 | 5.79E-02 | -1.34E-02 | 8.55E-04 | 9.27E-04 | -1.19E-04 | -1.25E-04 |
| 9 | 7.26 | -7.56E-02 | 3.5E-03 | 6.01E-03 | 1.38E-04 | -1.24E-03 | 3.95E-05 | 1.5E-04 |
| 10 | -7.56 | -6.3E-02 | 1.98E-02 | -5.72E-03 | 8.41E-04 | -2.32E-05 | -2.24E-05 | 4.72E-06 |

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
| 9 | -2.57E-05 |
| 10 | -3.34E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.64 | mm | 0.0211 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.03 | mm | 0.0322 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.95 | mm | 0.0956 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.78 | mm | 0.0222 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.26 | mm | 0.0181 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
