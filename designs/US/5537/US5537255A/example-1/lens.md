# Zoom lens, 12 elements, 1 to 10 mm, f/1.65

- lens: US5537255A/example-1
- source: US5537255A
- example: Example 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.65
- half_field_deg: 30 to 3.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements and 1 aspheric
surface. The focal length is 1 to 10 mm at f/1.65, with a half field of 30 to 3.3 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d20 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 30 | 0.17 | 5.22 | 3.66 | 0.77 | 0.801351 |
| 2 | 3.16 | 1.65 | not given | 3.13 | 2.26 | 2.52 | 1.91 | 0.803071 |
| 3 | 10 | 1.65 | 3.3 | 5.1 | 0.29 | 3.66 | 0.77 | 0.8031505 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.594 | 0.365 | 1.80518 / 25.4 | element 1 |
| 2 | 6.828 | 1.692 | 1.60311 / 60.7 | element 2 |
| 3 | -28.839 | 0.038 | air |  |
| 4 | 6.378 | 0.826 | 1.713 / 53.8 | element 3 |
| 5 | 19.459 | d5 | air |  |
| 6 | 9.036 | 0.173 | 1.83481 / 42.7 | element 4 |
| 7 | 1.999 | 0.979 | air |  |
| 8 | -2.548 | 0.173 | 1.6968 / 55.5 | element 5 |
| 9 | 2.548 | 0.567 | 1.84666 / 23.8 | element 6 |
| 10 | -66.371 | d10 | air |  |
| 11 | 15.654 | 0.134 | 1.60311 / 60.7 | element 7 |
| 12 | 2.615 | 1.202 | air |  |
| 13 | infinity | 0.288 | air | stop |
| 14 | 6.995 | 1.038 | 1.60342 / 38 | element 8, asphere |
| 15 | -7.386 | d15 | air |  |
| 16 | 18.068 | 0.653 | 1.51633 / 64.2 | element 9 |
| 17 | -7.391 | 0.028 | air |  |
| 18 | 9.398 | 0.173 | 1.80518 / 25.4 | element 10 |
| 19 | 3.107 | 1.153 | 1.48749 / 70.2 | element 11 |
| 20 | -6.861 | d20 | air |  |
| 21 | 4.171 | 0.5 | 1.48749 / 70.2 | element 12 |
| 22 | 9.997 | 0.769 | air |  |
| 23 | infinity | 0.48 | 1.51633 / 64.2 | plate |
| 24 | infinity | 3.846 | 1.60342 / 38 | plate |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -0.469 | 1.348E-04 | 1.148E-04 | 1.867E-06 | -1.461E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 3.16 | mm | 0.0126 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.04 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 9 is printed as -2.548 and that of surface 20 as 6.861. Used here: 2.548 and
  -6.861. Then all three focal lengths fit within 0.1 % and the image stays in place; example 2 has
  the same signs.
- Lengths are for a wide-angle focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
