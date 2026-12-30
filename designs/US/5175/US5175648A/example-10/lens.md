# Zoom lens, 10 elements, 29.07 to 78.17 mm, f/3.22 to 7.77

- lens: US5175648A/example-10
- source: US5175648A
- example: Example 10 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.07 to 78.17
- f_number: 3.22 to 7.77
- half_field_deg: 36.45 to 15.17
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 29.07 to 78.17 mm at f/3.22 to 7.77, with a half field of 36.45 to
15.17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 29.07 | 3.22 | 36.45 | 9.6 | 10.5 | 8.506822 |
| 2 | 48 | not given | not given | 5.06 | 6.24 | 23.66825 |
| 3 | 78.17 | 7.77 | 15.17 | 1.6 | 3.6 | 46.49678 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -41.306 | 0.8 | 1.7725 / 49.6 | element 1 |
| 2 | 214.733 | 0.5 | air |  |
| 3 | 26.064 | 1 | 1.7859 / 44.2 | element 2 |
| 4 | 13.868 | 2.5 | air |  |
| 5 | 18.342 | 3.6 | 1.68893 / 31.1 | element 3 |
| 6 | 52.587 | d6 | air |  |
| 7 | 27.813 | 2.5 | 1.51633 / 64.1 | element 4 |
| 8 | 192.426 | 0.2 | air |  |
| 9 | 17.114 | 2.21 | 1.80518 / 25.4 | element 5 |
| 10 | 9.217 | 4 | 1.51823 / 59 | element 6 |
| 11 | -38.755 | 0.8 | air |  |
| 12 | -16.492 | 2 | 1.492 / 57 | element 7 |
| 13 | -13.484 | d13 | air | asphere |
| 14 | -31.825 | 2.5 | 1.492 / 57 | element 8 |
| 15 | -35.627 | 0.2 | air | asphere |
| 16 | -26.118 | 2.5 | 1.72825 / 28.5 | element 9 |
| 17 | -15.199 | 4.29 | air |  |
| 18 | -10.943 | 1.2 | 1.7725 / 49.6 | element 10 |
| 19 | -258.791 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 13 | 0.048083 | 4.73156E-05 | 9.53306E-08 |
| 15 | 9.14536 | 8.20679E-06 | 1.2382E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.07 | mm | 0.116 | printed | Example 10 in text.md |
| f_2 | focal length | position 2 | 48 | mm | 0.192 | printed | Example 10 in text.md |
| f_3 | focal length | position 3 | 78.17 | mm | 0.313 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A_1 and A_2 are the terms of 4th and 6th order; K is the conic constant.
- At the longest focal length the spherical aberration is larger than in the other examples (1.6 mm
  at the edge of the opening). With the sixth-order term of surface 15 negative (-1.2382 x 10^-7) it
  is within 0.16 mm there and smaller at the middle position too, so a minus sign may be lost. This
  is not proven; the printed value is kept.
- The table was read by an AI from the text of the patent and traced before it was taken.
