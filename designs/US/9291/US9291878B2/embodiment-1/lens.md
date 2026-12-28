# Camera lens, 14 elements, 41.649 mm, f/1.25

- lens: US9291878B2/embodiment-1
- source: US9291878B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 41.649
- f_number: 1.25
- half_field_deg: 14.71
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Single focal
length lens system, interchangeable lens apparatus and camera system". It has 14 elements and 2
aspheric surfaces. The focal length is 41.649 mm at f/1.25, with a half field of 14.71 degrees.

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
- Half field: 14.7086 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.9493 | 4.5805 | 2.00069 / 25.5 | element 1 |
| 2 | -293.917 | 0.4 | air |  |
| 3 | 22.6864 | 3.9287 | 1.91082 / 35.2 | element 2 |
| 4 | 27.2253 | 2.8623 | air |  |
| 5 | 66.1463 | 0.9 | 1.71736 / 29.5 | element 3 |
| 6 | 19.536 | 7.7799 | air |  |
| 7 | -32.8955 | 0.85 | 1.74077 / 27.8 | element 4 |
| 8 | 36.4452 | 6.4341 | 1.72916 / 54.7 | element 5 |
| 9 | -38.9063 | 1.9076 | air |  |
| 10 | -24.2257 | 0.85 | 1.738 / 32.3 | element 6 |
| 11 | -251.2007 | 4.8491 | 1.91082 / 35.2 | element 7 |
| 12 | -31.3299 | 0.9 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 36.0121 | 4.9227 | 1.7725 / 49.5 | element 8, asphere |
| 15 | -275.6687 | 1.6999 | air |  |
| 16 | 426.0338 | 0.8 | 1.64769 / 33.8 | element 9 |
| 17 | 24.441 | 6.8852 | air |  |
| 18 | 21.7148 | 2.4522 | 1.497 / 81.6 | element 10 |
| 19 | 26.4049 | 2.5126 | air |  |
| 20 | 32.7125 | 3.1808 | 1.7725 / 49.5 | element 11, asphere |
| 21 | 265.8648 | 0.6383 | air |  |
| 22 | 59.2249 | 0.9 | 1.58144 / 40.9 | element 12 |
| 23 | 20.262 | 2.8811 | air |  |
| 24 | 41.2188 | 5.4859 | 1.91082 / 35.2 | element 13 |
| 25 | -28.465 | 0.9 | 1.72047 / 34.7 | element 14 |
| 26 | 152.6425 | 14.8989 | air |  |
| 27 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 14 | 0 | -8.82474E-07 | -2.66575E-08 | 6.28551E-10 | -8.63242E-12 | 7.02096E-14 | -3.41463E-16 | 9.61591E-19 |
| 20 | 0 | -2.65682E-06 | 7.87795E-08 | -3.97424E-09 | 1.04942E-10 | -1.57641E-12 | 1.36945E-14 | -6.66305E-17 |

| surface | A18 | A20 |
|---|---|---|
| 14 | -1.41336E-21 | 8.03991E-25 |
| 20 | 1.60419E-19 | -1.29884E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41.6492 | mm | 0.167 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.7086 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
