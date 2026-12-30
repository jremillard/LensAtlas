# Zoom lens, 14 elements, 1 to 10 mm, f/1.65 to 1.95

- lens: US5530592A/example-6
- source: US5530592A
- example: Example 6 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.65 to 1.95
- half_field_deg: 28.2 to 3.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 14
elements and 1 aspheric surface. The focal length is 1 to 10 mm at f/1.65 to 1.95, with a half field
of 28.2 to 3.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28.2 | 0.25 | 5.35 | 2.61 | 0.8178939 |
| 2 | 3.15 | not given | not given | 3.29 | 2.3 | 2.02 | 1.410049 |
| 3 | 10 | 1.95 | 3.65 | 5.33 | 0.27 | 2.61 | 0.8183121 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.257 | 0.285 | 1.80518 / 25.4 | element 1 |
| 2 | 5.953 | 0.267 | air |  |
| 3 | 7.776 | 0.803 | 1.497 / 81.6 | element 2 |
| 4 | -246.325 | 0.035 | air |  |
| 5 | 5.666 | 0.928 | 1.6968 / 55.5 | element 3 |
| 6 | 226.941 | d6 | air |  |
| 7 | 5.144 | 0.142 | 1.883 / 40.8 | element 4 |
| 8 | 1.664 | 0.667 | air |  |
| 9 | -2.6 | 0.142 | 1.6968 / 55.5 | element 5 |
| 10 | 2.617 | 0.178 | air |  |
| 11 | 3.115 | 0.392 | 1.84666 / 23.8 | element 6 |
| 12 | -21.49 | d12 | air |  |
| 13 | infinity | 0.267 | air | stop |
| 14 | 8.69 | 0.714 | 1.61293 / 37 | element 7, asphere |
| 15 | -1.618 | 0.142 | 1.7725 / 49.6 | element 8 |
| 16 | -17.47 | d16 | air |  |
| 17 | -80.048 | 0.446 | 1.48749 / 70.2 | element 9 |
| 18 | -4.119 | 0.026 | air |  |
| 19 | 8.509 | 0.178 | 1.84666 / 23.8 | element 10 |
| 20 | 2.945 | 0.714 | 1.48749 / 70.2 | element 11 |
| 21 | -11.983 | 0.026 | air |  |
| 22 | 3.435 | 0.5 | 1.51633 / 64.2 | element 12 |
| 23 | -25.034 | 0.714 | air |  |
| 24 | infinity | 0.446 | 1.51633 / 64.2 | element 13 |
| 25 | infinity | 3.571 | 1.60342 / 38 | element 14 |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 9.753 | -2.024E-05 | 1.009E-03 | -2.656E-05 | 3.29E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 3.15 | mm | 0.0126 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.04 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints B = -1.009e-03 for surface 14. The sign is read as plus: with minus the light
  misses the focus by ten times more at all three positions, and example 7, almost the same lens,
  has B = +2.131e-03.
- The table was read by an AI from the text of the patent and traced before it was taken.
