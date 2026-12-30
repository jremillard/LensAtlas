# Zoom lens, 12 elements, 1 to 9.57 mm, f/1.85 to 2.74

- lens: US5221994A/example-1
- source: US5221994A
- example: Example 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.57
- f_number: 1.85 to 2.74
- half_field_deg: 27.7 to 3.14
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 12
elements and 1 aspheric surface. The focal length is 1 to 9.57 mm at f/1.85 to 2.74, with a half
field of 27.7 to 3.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 27.7 | 0.13 | 3.22 | 1.11 | 0.82 | 0.9089498 |
| 2 | 3.08 | not given | not given | 1.92 | 1.44 | 0.5 | 1.43 | 0.9101019 |
| 3 | 9.57 | 2.74 | 3.14 | 3.11 | 0.25 | 1.15 | 0.86 | 0.8348774 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.946 | 0.163 | 1.80518 / 25.4 | element 1 |
| 2 | 3.033 | 1.09 | 1.58913 / 61.2 | element 2 |
| 3 | -26.51 | 0.032 | air |  |
| 4 | 2.977 | 0.327 | 1.60311 / 60.7 | element 3 |
| 5 | 4.339 | d5 | air |  |
| 6 | 3.442 | 0.098 | 1.883 / 40.8 | element 4 |
| 7 | 1.034 | 0.588 | air |  |
| 8 | -1.24 | 0.082 | 1.48749 / 70.2 | element 5 |
| 9 | 1.691 | 0.295 | 1.84666 / 23.8 | element 6 |
| 10 | 11.299 | d10 | air |  |
| 11 | infinity | 0.245 | air |  |
| 12 | 2.573 | 0.59 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -2.662 | 0.049 | air |  |
| 14 | -2.183 | 0.114 | 1.7859 / 44.2 | element 8 |
| 15 | -4.267 | d15 | air |  |
| 16 | 4.143 | 0.114 | 1.84666 / 23.8 | element 9 |
| 17 | 1.549 | 0.639 | 1.51742 / 52.4 | element 10 |
| 18 | -2.843 | 0.024 | air |  |
| 19 | 3.107 | 0.278 | 1.51633 / 64.1 | element 11 |
| 20 | 9.523 | d20 | air |  |
| 21 | infinity | 0.819 | 1.51633 / 64.1 | element 12 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -1.421E-02 | 6.464E-03 | -2.421E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 3.08 | mm | 0.0123 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 9.57 | mm | 0.0383 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The powers of ten are printed as "D 02" and "D 03", with a lost minus sign (the text says "D(-0x)
  means 10^-x"). Used here: 10^-2 and 10^-3.
- The table was read by an AI from the text of the patent and traced before it was taken.
