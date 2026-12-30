# Projection lens, 5 elements, 127.3 mm, f/1.18

- lens: US4950062A/embodiment-4
- source: US4950062A
- example: Embodiment 4 in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 127.3
- f_number: 1.18
- half_field_deg: 23.75
- wavelength_um: 0.5461
- reading: AI

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens". It
has 5 elements and 4 aspheric surfaces. The focal length is 127.3 mm at f/1.18, with a half field of
23.75 degrees.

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
- Half field: 23.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 233.83 | 11.32 | 1.493834 / 56.9 | element 1, asphere |
| 2 | -9416.98 | 84.61 | air | asphere |
| 3 | 94.529 | 35.46 | 1.518253 / 64 | element 2 |
| 4 | -147.706 | 0.94 | air |  |
| 5 | -144.721 | 4.72 | 1.624084 / 36.1 | element 3 |
| 6 | -662.684 | 15.49 | air |  |
| 7 | 369.001 | 11.32 | 1.493834 / 56.9 | element 4, asphere |
| 8 | -356.409 | 56.11 | air | asphere |
| 9 | -55.784 | 4.72 | 1.518253 / 64 | element 5 |
| 10 | infinity | 8.9 | 1.4 |  |
| 11 | infinity | 10.4 | 1.54 |  |
| 12 | infinity | -14.34552 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -13.5632 | -7.51572E-11 | -3.1396E-11 | 3.85386E-15 | -5.6577E-19 |
| 2 | -0.000716866 | -7.77068E-08 | -6.65768E-12 | -6.77187E-16 | -7.56652E-21 |
| 7 | -1.57644 | 4.87928E-07 | -2.90144E-11 | 6.71503E-14 | -6.2303E-18 |
| 8 | -132.102 | 5.025E-07 | -3.73564E-11 | 1.10709E-13 | -1.76059E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 127.3 | mm | 0.509 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens projects the picture of a cathode ray tube. The table counts from the screen. Surfaces 10
  to 12 are the cooling liquid and the face plate of the tube.
- The printed ratio d12/f1 follows from the table.
- The text of the patent prints 1.5818253 for the glass with the Abbe number 64.0. It is 1.518253,
  as in embodiment 3; the printed focal length then follows.
- The text of the patent prints r2 = 9416.980. It is -9416.980: only then the printed focal length
  and d12/f1 = 0.183 follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
