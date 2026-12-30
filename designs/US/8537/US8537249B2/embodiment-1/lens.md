# Zoom lens, 15 elements, 17.51 mm, f/3.61

- lens: US8537249B2/embodiment-1
- source: US8537249B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.51
- f_number: 3.61
- half_field_deg: 34.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 15 elements and 5 aspheric surfaces. The focal length is 17.51
mm at f/3.61, with a half field of 34.96 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.9582 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.2046 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 29.6988 | 8.1043 | 1.72916 / 54.7 | element 2 |
| 3 | -489.5563 | 0.1436 | 1.5134 / 52.9 | element 3 |
| 4 | -312.868 | 1 | air | asphere |
| 5 | -277.3553 | 0.95 | 1.91082 / 35.2 | element 4 |
| 6 | 12.9773 | 3.8376 | air |  |
| 7 | -35.4421 | 1.2 | 1.694 / 56.3 | element 5, asphere |
| 8 | 31.6782 | 0.15 | air |  |
| 9 | 22.2216 | 2.3852 | 1.94595 / 18 | element 6 |
| 10 | 182.3018 | 27.4284 | air |  |
| 11 | 13.5583 | 3.0013 | 1.68893 / 31.2 | element 7 |
| 12 | 66.9335 | 0.15 | air |  |
| 13 | 23.9304 | 0.6 | 1.90366 / 31.3 | element 8 |
| 14 | 9.5518 | 3.4507 | 1.5067 / 70.5 | element 9 |
| 15 | 315.4854 | 1.6558 | air | asphere |
| 16 | infinity | 3.5 | air | stop |
| 17 | 31.8249 | 3.2047 | 1.587 / 59.6 | element 10, asphere |
| 18 | -10.701 | 0.5 | 1.84666 / 23.8 | element 11 |
| 19 | -19.1989 | 3.178 | air |  |
| 20 | 60.6783 | 0.6 | 1.91082 / 35.2 | element 12 |
| 21 | 13.211 | 2.191 | air |  |
| 22 | -10.4201 | 0.5 | 1.7725 / 49.6 | element 13 |
| 23 | 775.0351 | 3.1907 | 1.7495 / 35 | element 14 |
| 24 | -12.0131 | 15.9762 | air |  |
| 25 | 22.9093 | 4.9523 | 1.5067 / 70.5 | element 15 |
| 26 | -448.7365 | 14.614443 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.68276E-06 | -7.0177E-10 | 2.77845E-09 | -2.11675E-11 |
| 7 | 0 | 6.7085E-06 | -1.69169E-07 | 2.77845E-09 | -2.11675E-11 |
| 15 | 0 | 8.00986E-05 | 2.24469E-07 | -7.00519E-10 | 3.20233E-11 |
| 17 | 0 | -8.47688E-06 | 2.0265E-07 | -1.08409E-08 | 2.03356E-10 |
| 26 | 0 | 7.93948E-06 | -5.27311E-08 | 1.48156E-11 | 4.16705E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.5102 | mm | 0.07 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 14.95 | mm | 0.0598 | printed | lens table of Embodiment 1 in text.md |
| ih | image height of the chief ray, magnitude | 34.9582 deg | 10.815 | mm | 0.216 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 14.6144), `ih`
  (calculated 11.0439). The patent means something else, or the number was misread.
- The space after surface 4, 10, 15, 19, 24 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
