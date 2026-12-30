# Zoom lens, 12 elements, 1 to 10 mm, f/1.65

- lens: US5537255A/example-2
- source: US5537255A
- example: Example 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.65
- half_field_deg: 28.6 to 3.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements and 1 aspheric
surface. The focal length is 1 to 10 mm at f/1.65, with a half field of 28.6 to 3.1 degrees. The
table gives 3 positions.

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
| 1 | 1 | 1.65 | 28.6 | 0.16 | 5.45 | 4.24 | 0.73 | 0.988191 |
| 2 | 3.01 | 1.65 | not given | 3.27 | 2.34 | 3.26 | 1.71 | 0.9912241 |
| 3 | 10 | 1.65 | 3.1 | 5.34 | 0.27 | 4.24 | 0.73 | 0.9891129 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.795 | 0.345 | 1.80518 / 25.4 | element 1 |
| 2 | 6.848 | 1.563 | 1.60311 / 60.7 | element 2 |
| 3 | -34.179 | 0.036 | air |  |
| 4 | 6.336 | 0.781 | 1.6968 / 55.5 | element 3 |
| 5 | 18.466 | d5 | air |  |
| 6 | 6.719 | 0.163 | 1.883 / 40.8 | element 4 |
| 7 | 1.886 | 0.883 | air |  |
| 8 | -2.618 | 0.163 | 1.6968 / 55.5 | element 5 |
| 9 | 2.618 | 0.527 | 1.84666 / 23.9 | element 6 |
| 10 | -28.311 | d10 | air |  |
| 11 | 36.586 | 0.145 | 1.60311 / 60.7 | element 7 |
| 12 | 2.965 | 1.463 | air |  |
| 13 | infinity | 0.272 | air | stop |
| 14 | 7.23 | 1.163 | 1.58313 / 59.4 | element 8, asphere |
| 15 | -6.015 | d15 | air |  |
| 16 | -19.888 | 0.636 | 1.48749 / 70.2 | element 9 |
| 17 | -6.758 | 0.027 | air |  |
| 18 | 6.751 | 0.2 | 1.80518 / 25.4 | element 10 |
| 19 | 3.233 | 1.163 | 1.48749 / 70.2 | element 11 |
| 20 | -7.636 | d20 | air |  |
| 21 | 5.161 | 0.454 | 1.48749 / 70.2 | element 12 |
| 22 | 22.483 | 0.727 | air |  |
| 23 | infinity | 0.454 | 1.51633 / 64.2 | plate |
| 24 | infinity | 3.636 | 1.60342 / 38 | plate |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0.8578 | -1.261E-03 | -1.258E-04 | 1.587E-04 | -3.942E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 3.01 | mm | 0.012 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.04 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a wide-angle focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
