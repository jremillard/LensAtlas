# Miniature camera lens, 5 elements, 3.54 mm, f/2.05

- lens: US8873165B1/embodiment-1
- source: US8873165B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.54
- f_number: 2.05
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Optical lens system". It has 5
elements and 10 aspheric surfaces. The focal length is 3.54 mm at f/2.05, with a half field of 39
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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.95 | 0.5 | 1.544 / 55.9 | element 1, stop, asphere |
| 2 | -7.71 | 0.09 | air | asphere |
| 3 | 5.37 | 0.25 | 1.632 / 23.4 | element 2, asphere |
| 4 | 1.64 | 0.26 | air | asphere |
| 5 | 4.42 | 0.5 | 1.544 / 55.9 | element 3, asphere |
| 6 | -22.05 | 0.46 | air | asphere |
| 7 | -2.2 | 0.56 | 1.535 / 55.5 | element 4, asphere |
| 8 | -0.83 | 0.03 | air | asphere |
| 9 | -40 | 0.71 | 1.535 / 55.5 | element 5, asphere |
| 10 | 1.04 | 0.29 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.69 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.14 | 3.85E-02 | 1.23E-02 | -6.28E-02 | 6.21E-02 | -3.16E-02 | 2.47E-03 | 0 |
| 2 | -40 | 5.39E-02 | -3.93E-02 | -1.35E-02 | -4.49E-03 | 1.65E-03 | 4.12E-03 | 0 |
| 3 | -11.9 | -4.18E-02 | 1.1E-01 | -1.04E-01 | -3.17E-02 | 5.81E-02 | -3.87E-03 | 0 |
| 4 | -7.3 | 2.32E-02 | 6.4E-02 | -6E-02 | -1.25E-03 | 1.58E-02 | -2.65E-04 | 0 |
| 5 | 6.89 | -8.06E-02 | 1.78E-02 | -3.33E-02 | 5.14E-02 | 1.06E-02 | -1.33E-02 | 0 |
| 6 | -40 | -3.66E-02 | -1.16E-02 | -2.28E-02 | -1.2E-02 | 2.64E-02 | 1.06E-03 | 0 |
| 7 | 2.09 | 5.01E-02 | 4.26E-02 | -2.05E-02 | -1.51E-03 | 3.37E-03 | -3.34E-03 | 3.43E-03 |
| 8 | -3.27 | -8.99E-02 | 8.46E-02 | -1.17E-02 | -6.23E-04 | 2.53E-04 | -3.44E-04 | -8.79E-05 |
| 9 | 49.3 | -5.79E-02 | -6.5E-03 | 7.2E-03 | 3.69E-04 | -1.19E-03 | 5.18E-05 | 1.51E-04 |
| 10 | -7.46 | -6.99E-02 | 2.6E-02 | -8.62E-03 | 1.51E-03 | -7.64E-05 | -2.66E-05 | 5.79E-06 |

| surface | A18 |
|---|---|
| 1 | 0 |
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 4.89E-05 |
| 9 | -2.83E-05 |
| 10 | -4E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.54 | mm | 0.0142 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.91 | mm | 0.0233 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.85 | mm | 0.0308 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.81 | mm | 0.0545 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.19 | mm | 0.0175 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.88 | mm | 0.015 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
