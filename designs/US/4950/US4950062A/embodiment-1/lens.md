# Projection lens, 6 elements, 136.9 mm, f/1.3

- lens: US4950062A/embodiment-1
- source: US4950062A
- example: Embodiment 1 in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 136.9
- f_number: 1.3
- half_field_deg: 22.5
- wavelength_um: 0.5461
- reading: AI

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens". It
has 6 elements and 5 aspheric surfaces. The focal length is 136.9 mm at f/1.3, with a half field of
22.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 179.293 | 13 | 1.493834 / 56.9 | element 1, asphere |
| 2 | 1145.071 | 69.12 | air | asphere |
| 3 | 114.744 | 27 | 1.518253 / 64 | element 2 |
| 4 | -190.183 | 0.65 | air |  |
| 5 | -259.096 | 4.8 | 1.624084 / 36.1 | element 3 |
| 6 | 329.668 | 20 | air |  |
| 7 | 129.605 | 15 | 1.493834 / 56.9 | element 4, asphere |
| 8 | -1238.692 | 68.62 | air | asphere |
| 9 | -54.366 | 5 | 1.493834 / 56.9 | element 5, asphere |
| 10 | -60 | 8.95 | 1.4 | element 6 |
| 11 | infinity | 15 | 1.54 |  |
| 12 | infinity | -18.67667 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -4.09552 | -2.36725E-08 | -1.86977E-11 | -1.76004E-15 | -2.26308E-19 |
| 2 | 219.798 | -4.88877E-08 | -2.1316E-11 | -2.61011E-16 | -2.98844E-19 |
| 7 | 3.52227 | 7.98589E-08 | 1.53595E-11 | -6.4676E-15 | 5.80399E-18 |
| 8 | -329.552 | 3.93128E-07 | 4.20446E-11 | -6.53621E-15 | 7.46446E-18 |
| 9 | -0.129981 | -9.55362E-07 | 3.2646E-10 | -2.31463E-14 | -7.77418E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 136.9 | mm | 0.548 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens projects the picture of a cathode ray tube. The table counts from the screen. Surfaces 10
  to 12 are the cooling liquid and the face plate of the tube.
- The printed ratio d12/f1 follows from the table.
- The text of the patent prints 1.5818253 for the glass with the Abbe number 64.0. It is 1.518253,
  as in embodiment 3; the printed focal length then follows.
- The table was read by an AI from the text of the patent and traced before it was taken.
