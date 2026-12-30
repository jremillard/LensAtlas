# Zoom lens, 6 elements, 5.43 to 10.34 mm, f/2.88 to 3.87

- lens: US6836375B1/example-2
- source: US6836375B1
- example: Example 2 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.43 to 10.34
- f_number: 2.88 to 3.87
- half_field_deg: 31.65 to 17.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the same". It has 6 elements and 3 aspheric surfaces. The focal length is 5.43 to 10.34 mm at
f/2.88 to 3.87, with a half field of 31.65 to 17.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 5.43 | 2.88 | 31.65 | 9.72 | 1.82 | 5.5 | 0.792934 |
| 2 | 7.7228 | not given | not given | 4.94 | 2.69 | 7.14 | 0.7943525 |
| 3 | 10.34 | 3.87 | 17.95 | 1.83 | 3.06 | 9.28 | 0.7898869 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.287 | 1.2 | 1.80238 / 40.8 | element 1 |
| 2 | 3.866 | 1.4 | air | asphere |
| 3 | 7.306 | 1.6 | 1.84666 / 23.9 | element 2 |
| 4 | 28.371 | d4 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | 4.025 | 2 | 1.7433 / 49.3 | element 3, asphere |
| 7 | -20.592 | 0.2 | air |  |
| 8 | 593.715 | 0.7 | 1.83243 / 23.9 | element 4 |
| 9 | 4.239 | d9 | air | asphere |
| 10 | 33.231 | 1.4 | 1.603112 / 60.6 | element 5 |
| 11 | -10.531 | d11 | air |  |
| 12 | infinity | 2.5 | 1.51633 / 64.1 | element 6 |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.69447 | 2.01718E-03 | -1.34866E-05 | -7.72533E-07 | 3.04415E-08 |
| 6 | 0.214569 | -1.00681E-03 | -4.46865E-05 | -7.87034E-06 | -3.05187E-07 |
| 9 | 0 | 3.04818E-03 | 4.91291E-04 | -5.84486E-05 | 7.22716E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.43 | mm | 0.0217 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 10.34 | mm | 0.0414 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: d9 at the shortest focal length is printed as 1.32. With 1.82 the printed
  focal length follows and the image stays in place at all positions; with 1.32 the focal length is
  5.354 and the image moves by 0.08 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
