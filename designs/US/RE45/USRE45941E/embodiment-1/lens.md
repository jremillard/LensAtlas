# Miniature camera lens, 5 elements, 4.815 mm, f/2.8

- lens: USRE45941E/embodiment-1
- source: USRE45941E
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.815
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens for solid-state
image pickup element". It has 5 elements and 10 aspheric surfaces. The focal length is 4.815 mm at
f/2.8.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.297 | 0.55 | 1.5247 / 56.26 | element 1, stop, asphere |
| 2 | 8384.615 | 0.411 | air | asphere |
| 3 | -6.17 | 0.299 | 1.6142 / 25.58 | element 2, asphere |
| 4 | 8.586 | 0.242 | air | asphere |
| 5 | 2.383 | 0.481 | 1.5247 / 56.26 | element 3, asphere |
| 6 | 3.46 | 0.658 | air | asphere |
| 7 | -2.32 | 0.815 | 1.5094 / 56 | element 4, asphere |
| 8 | -1.502 | 0.217 | air | asphere |
| 9 | 2.288 | 0.897 | 1.5094 / 56 | element 5, asphere |
| 10 | 1.274 | 0.714 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.635 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.175 | -5.423E-03 | -2.923E-03 | -1.511E-02 | 2.424E-03 | -1.233E-02 | 3.275E-03 | 4.002E-03 |
| 2 | 0 | 8.525E-03 | -2.136E-02 | -1.41E-02 | -1.071E-02 | 3.924E-03 | 0 | 0 |
| 3 | 2.471 | 1.427E-01 | -1.124E-01 | 5.307E-02 | -1.649E-02 | -1.541E-02 | 1.183E-02 | 0 |
| 4 | 0 | 9.163E-02 | -4.267E-02 | 9.557E-03 | 1.336E-02 | -1.497E-02 | 5.154E-03 | 0 |
| 5 | -7.218 | -4.203E-02 | -4.711E-03 | -2.518E-03 | 2.523E-03 | 0 | 0 | 0 |
| 6 | -1.443 | -4.458E-02 | -3.915E-03 | -4.687E-04 | 4.421E-04 | 0 | 0 | 0 |
| 7 | -0.455 | 5.934E-02 | -4.778E-02 | 2.552E-02 | -7.375E-03 | 9.592E-04 | 0 | 0 |
| 8 | -0.645 | 2.946E-02 | -6.592E-03 | -1.052E-03 | 1.407E-03 | -1.257E-04 | 0 | 0 |
| 9 | -3.909 | -6.925E-02 | 1.547E-02 | -1.984E-03 | 4.124E-05 | 2.05E-05 | -1.537E-06 | -5.993E-09 |
| 10 | -3.515 | -4.4E-02 | 1.076E-02 | -2.049E-03 | 2.486E-04 | -1.983E-05 | 1.014E-06 | -2.577E-08 |
| 12 | 0.003924 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.815 | mm | 0.0193 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.379 | mm | 0.035 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.258 | mm | 0.0501 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number.
