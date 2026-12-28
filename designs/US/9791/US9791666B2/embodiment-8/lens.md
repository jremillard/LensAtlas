# Miniature camera lens, 4 elements, 4.01 mm, f/2.1

- lens: US9791666B2/embodiment-8
- source: US9791666B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.01
- f_number: 2.1
- half_field_deg: 17
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 4.01 mm at f/2.1, with a half field of 17 degrees.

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
- Half field: 17.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.864 | 0.982 | 1.544 / 55.9 | element 1, asphere |
| 2 | -2.967 | -0.125 | air | asphere |
| 3 | infinity | 0.175 | air | stop |
| 4 | -3.647 | 1.826 | 1.633 / 23.4 | element 2, asphere |
| 5 | -8.761 | 0.543 | air | asphere |
| 6 | -2.871 | 0.3 | 1.633 / 23.4 | element 3, asphere |
| 7 | -5.828 | 0.067 | air | asphere |
| 8 | -2.004 | 0.367 | 1.544 / 55.9 | element 4, asphere |
| 9 | -30.83 | 0.3 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.119 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -7.1033 | 1.1725E-01 | -1.0789E-01 | 6.748E-02 | -3.5887E-02 | 0 | 0 |
| 2 | -1.0069 | 6.9593E-03 | -3.2234E-02 | 2.5629E-03 | 0 | 0 | 0 |
| 4 | 4.9233 | 4.9699E-02 | -7.272E-02 | 2.7729E-01 | -5.5807E-01 | 5.7763E-01 | -2.2973E-01 |
| 5 | -50 | -1.3199E-03 | 8.2085E-02 | -2.3948E-01 | 6.7925E-01 | -9.0777E-01 | 4.9519E-01 |
| 6 | -1 | -3.8041E-01 | 3.1694E-01 | -5.4836E-01 | 9.1649E-01 | -6.0326E-01 | 0 |
| 7 | 26.275 | 3.5008E-01 | -1.9242E-01 | -1.5468E+00 | 3.1529E+00 | -2.2155E+00 | 5.2263E-01 |
| 8 | -7.9943 | 8.9369E-01 | -1.4357E+00 | 5.1213E-01 | 5.3023E-01 | -3.5063E-01 | -5.0573E-05 |
| 9 | -1 | 2.2598E-01 | -5.2207E-01 | 6.1235E-01 | -5.2575E-01 | 2.6978E-01 | -5.8535E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.01 | mm | 0.016 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.27 | mm | 0.0182 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.46 | mm | 0.0917 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.31 | mm | 0.0745 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.96 | mm | 0.0317 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
