# Zoom lens, 12 elements, 1 to 9.5 mm, f/1.85 to 2.82

- lens: US5221994A/example-3
- source: US5221994A
- example: Example 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.5
- f_number: 1.85 to 2.82
- half_field_deg: 27.7 to 3.16
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 12
elements and 1 aspheric surface. The focal length is 1 to 9.5 mm at f/1.85 to 2.82, with a half
field of 27.7 to 3.16 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 27.7 | 0.13 | 3.22 | 1.15 | 0.82 | 0.8994698 |
| 2 | 3.07 | not given | not given | 1.92 | 1.44 | 0.52 | 1.45 | 0.8904535 |
| 3 | 9.5 | 2.82 | 3.16 | 3.11 | 0.25 | 1.15 | 0.82 | 0.9017091 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.505 | 0.163 | 1.80518 / 25.4 | element 1 |
| 2 | 2.968 | 1.09 | 1.51633 / 64.1 | element 2 |
| 3 | -17.857 | 0.032 | air |  |
| 4 | 3.015 | 0.327 | 1.60311 / 60.7 | element 3 |
| 5 | 4.581 | d5 | air |  |
| 6 | 3.442 | 0.098 | 1.883 / 40.8 | element 4 |
| 7 | 1.017 | 0.588 | air |  |
| 8 | -1.275 | 0.082 | 1.48749 / 70.2 | element 5 |
| 9 | 1.641 | 0.295 | 1.84666 / 23.8 | element 6 |
| 10 | 10.618 | d10 | air |  |
| 11 | infinity | 0.245 | air |  |
| 12 | 2.384 | 0.623 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -2.649 | 0.07 | air |  |
| 14 | -2.017 | 0.114 | 1.74077 / 27.8 | element 8 |
| 15 | -4.414 | d15 | air |  |
| 16 | 2.967 | 0.131 | 1.84666 / 23.8 | element 9 |
| 17 | 1.879 | 0.067 | air |  |
| 18 | 3.015 | 0.426 | 1.48749 / 70.2 | element 10 |
| 19 | -3.015 | 0.024 | air |  |
| 20 | 2.786 | 0.278 | 1.48749 / 70.2 | element 11 |
| 21 | 10.084 | d21 | air |  |
| 22 | infinity | 0.819 | 1.51633 / 64.1 | element 12 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -7.767E-03 | 1.563E-03 | 1.829E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 3.07 | mm | 0.0123 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 9.5 | mm | 0.038 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The powers of ten are printed as "D 02" and "D 03", with a lost minus sign (the text says "D(-0x)
  means 10^-x"). Used here: 10^-2 and 10^-3.
- The table was read by an AI from the text of the patent and traced before it was taken.
