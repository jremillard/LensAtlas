# Zoom lens, 13 elements, 4.14 to 32.05 mm, f/2.9 to 3.93

- lens: US7256946B2/embodiment-2
- source: US7256946B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.14 to 32.05
- f_number: 2.9 to 3.93
- half_field_deg: 43 to 6.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Zoom lens having a wide angle of view and
a high zooming ratio and a camera employing the same". It has 13 elements and 4 aspheric surfaces.
The focal length is 4.14 to 32.05 mm at f/2.9 to 3.93, with a half field of 43 to 6.5 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d22 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.14 | 2.9 | 43 | 1 | 16.499 | 1.002 | 1.51 | 2.495 | 1.090382 |
| 2 | 11.5 | 3.71 | 17.5 | 13.59 | 4.981 | 1.642 | 8.47 | 2.737 | 1.083187 |
| 3 | 32.05 | 3.93 | 6.5 | 31.909 | 1 | 2.192 | 16.406 | 0.984 | 1.070531 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.132 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 35.49 | 4.88 | 1.48749 / 70.2 | element 2 |
| 3 | 400.839 | 0.1 | air |  |
| 4 | 43.208 | 3.16 | 1.497 / 81.5 | element 3 |
| 5 | 149.15 | d5 | air |  |
| 6 | 42.056 | 1.3 | 1.83481 / 42.7 | element 4 |
| 7 | 7.452 | 4.11 | air |  |
| 8 | -21.42 | 1.25 | 1.8047 / 41 | element 5 |
| 9 | 12.354 | 2.16 | air | asphere |
| 10 | 41.815 | 2.49 | 1.84666 / 23.8 | element 6 |
| 11 | -17.511 | 1 | 1.7725 / 49.6 | element 7 |
| 12 | -37.436 | d12 | air |  |
| 13 | infinity | 0.8 | air | stop in the patent, stop |
| 14 | 10.372 | 3.72 | 1.5254 / 70.4 | element 8, asphere |
| 15 | -9.666 | 0.14 | air | asphere |
| 16 | -27.271 | 4.5 | 1.497 / 81.5 | element 9 |
| 17 | -6.583 | 1.28 | 1.84666 / 23.8 | element 10 |
| 18 | -8.507 | d18 | air |  |
| 19 | -9.788 | 1.47 | 1.48749 / 70.2 | element 11 |
| 20 | -7.992 | 1.37 | air |  |
| 21 | -17.081 | 1 | 1.83819 / 24.8 | element 12, asphere |
| 22 | 12.32 | d22 | air |  |
| 23 | 17.694 | 2.94 | 1.5168 / 64.2 | element 13 |
| 24 | -14.846 | d24 | air |  |
| 25 | infinity | 1.22 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -1 | -1.04756E-04 | 2.07057E-07 | 7.42278E-08 | -1.3178E-09 |
| 14 | -1 | -2.81949E-04 | -6.23993E-06 | -1.10578E-07 | 0 |
| 15 | -1 | 1.15469E-04 | -6.14473E-06 | 0 | 0 |
| 21 | -1 | -7.0504E-04 | -1.1268E-05 | -2.92203E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.14 | mm | 0.0166 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 32.05 | mm | 0.128 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
