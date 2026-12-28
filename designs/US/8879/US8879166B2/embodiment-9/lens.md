# Miniature camera lens, 6 elements, 3.9 mm, f/2.35

- lens: US8879166B2/embodiment-9
- source: US8879166B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 2.35
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.9 mm at f/2.35, with a
half field of 36.9 degrees.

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
- Half field: 36.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.725 | 0.51 | 1.53 / 55.8 | element 1, asphere |
| 2 | -14.834 | -0.035 | air | asphere |
| 3 | infinity | 0.125 | air | stop |
| 4 | -3.214 | 0.24 | 1.634 / 23.8 | element 2, asphere |
| 5 | -32.705 | 0.062 | air | asphere |
| 6 | 2.06 | 0.285 | 1.608 / 25.7 | element 3, asphere |
| 7 | 1.871 | 0.365 | air | asphere |
| 8 | 20.986 | 0.438 | 1.544 / 55.9 | element 4, asphere |
| 9 | -68.864 | 0.245 | air | asphere |
| 10 | -3.241 | 0.485 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.185 | 0.349 | air | asphere |
| 12 | 9.69 | 0.514 | 1.53 / 55.8 | element 6, asphere |
| 13 | 1.213 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.499 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.9451 | 1.0141E-01 | -1.4923E-01 | 3.2156E-01 | -6.5465E-01 | 5.9508E-01 | -2.2109E-01 |
| 2 | -1 | -8.6152E-02 | 1.6945E-02 | 1.8698E-01 | -5.6535E-01 | 6.8494E-01 | -3.3023E-01 |
| 4 | -3.1599 | 1.3487E-01 | -1.1865E-01 | 2.1845E-01 | -4.4278E-01 | 6.8577E-01 | -4.5621E-01 |
| 5 | -30 | 4.334E-02 | -3.7184E-02 | -9.1713E-02 | 6.9942E-03 | 1.2791E-01 | -1.7873E-01 |
| 6 | 2.8972 | -3.2348E-01 | 7.8069E-02 | -2.6308E-01 | 3.1632E-01 | -2.4569E-01 | 0 |
| 7 | 1.9348 | -1.7913E-01 | -1.2206E-02 | -2.1231E-03 | 6.2994E-02 | -6.0347E-02 | 3.0866E-03 |
| 8 | 3 | -8.1726E-02 | -1.503E-02 | 9.7706E-03 | 7.2151E-03 | 7.1867E-03 | -4.1367E-03 |
| 9 | 3 | -3.5489E-02 | -6.1115E-02 | -1.5002E-02 | 7.9002E-03 | 2.7177E-03 | 4.9159E-03 |
| 10 | -1.3271 | 1.3955E-01 | -4.6787E-03 | -1.581E-01 | 1.3307E-01 | -5.955E-02 | 1.2093E-02 |
| 11 | -4.8742 | -3.1354E-02 | 1.391E-01 | -1.0835E-01 | 3.3866E-02 | -4.3712E-03 | 9.8286E-06 |
| 12 | -1 | -9.3221E-02 | -1.8133E-02 | 2.6921E-02 | -7.7182E-03 | 7.419E-04 | 8.0095E-07 |
| 13 | -5.664 | -7.8001E-02 | 2.5371E-02 | -7.2074E-03 | 1.3922E-03 | -1.751E-04 | 1.0719E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.95 | mm | 0.0236 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.64 | mm | 0.0451 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -78.88 | mm | 0.631 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 29.61 | mm | 0.237 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.17 | mm | 0.0254 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.67 | mm | 0.0214 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated -78.0322): weak element; rounding of the printed radii
  explains -78.03 against printed -78.88.
