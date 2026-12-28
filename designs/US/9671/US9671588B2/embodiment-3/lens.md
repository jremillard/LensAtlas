# Miniature camera lens, 6 elements, 4 mm, f/2.2

- lens: US9671588B2/embodiment-3
- source: US9671588B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 2.2
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4 mm at f/2.2, with a half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.234 | air | stop |
| 2 | 1.641 | 0.364 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.533 | 0.171 | air | asphere |
| 4 | 2.242 | 0.632 | 1.592 / 60.6 | element 2, asphere |
| 5 | -4.344 | 0.072 | air | asphere |
| 6 | -97.807 | 0.265 | 1.65 / 21.5 | element 3, asphere |
| 7 | 3.084 | 0.51 | air | asphere |
| 8 | 8.562 | 0.31 | 1.65 / 21.5 | element 4, asphere |
| 9 | 6.735 | 0.319 | air | asphere |
| 10 | -3.775 | 0.562 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.87 | 0.05 | air | asphere |
| 12 | 20.329 | 0.498 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.987 | 0.8 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.23625 | -2.9819E-02 | -1.9524E-02 | 1.1402E-02 | -9.6681E-03 | 0 | 0 |
| 3 | -0.51323 | -4.2192E-02 | -3.7052E-02 | 3.0115E-03 | 0 | 0 | 0 |
| 4 | -6.3496 | 4.4302E-02 | -5.3859E-02 | -2.694E-02 | 2.0339E-02 | 0 | 0 |
| 5 | -85.546 | 9.0303E-04 | -1.9805E-01 | 1.9648E-01 | -7.0527E-02 | 0 | 0 |
| 6 | 90 | 1.4707E-01 | -4.2318E-01 | 4.9123E-01 | -2.2873E-01 | 2.83E-02 | 0 |
| 7 | 4.7426 | 4.7795E-03 | -1.1289E-01 | 1.1398E-01 | -3.991E-02 | -4.5156E-03 | 0 |
| 8 | -90 | -1.1006E-01 | 3.7911E-02 | -2.511E-02 | -3.2822E-02 | 1.7673E-02 | 0 |
| 9 | -18.336 | -2.105E-01 | 2.1305E-01 | -2.2483E-01 | 1.622E-01 | -7.9151E-02 | 1.718E-02 |
| 10 | 0.41711 | -2.7733E-01 | 1.4087E-01 | 1.967E-01 | -2.2965E-01 | 8.3773E-02 | -1.1045E-02 |
| 11 | -3.1586 | -8.8569E-02 | -1.1462E-01 | 3.0457E-01 | -2.0229E-01 | 5.6359E-02 | -5.8255E-03 |
| 12 | 3.1571 | -2.8139E-02 | 1.985E-02 | -1.2431E-02 | 3.6192E-03 | -4.7701E-04 | 2.3696E-05 |
| 13 | -6.1836 | -6.34E-02 | 2.4929E-02 | -6.9183E-03 | 1.0336E-03 | -8.1559E-05 | 2.8318E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 220.35 | mm | 1.76 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.59 | mm | 0.0207 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.59 | mm | 0.0367 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -51.98 | mm | 0.416 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.95 | mm | 0.0156 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.92 | mm | 0.0154 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element1` (calculated 228.378): nearly powerless element (220.35 printed,
  228 from the rounded table).
