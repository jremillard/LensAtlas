# Zoom lens, 5 elements, 23.9 to 48.3 mm, f/5.9 to 9.2

- lens: US5991095A/embodiment-3
- source: US5991095A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 23.9 to 48.3
- f_number: 5.9 to 9.2
- half_field_deg: 35.4 to 19.6
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom lens by Fuji for a compact camera, 23.9 to 48.3 mm at f/5.9 to f/9.2. A positive group
of three lenses stands in front of a negative group of two. Two plastic lenses have aspheric faces
on both sides.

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

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 23.9 | 5.9 | 35.4 | 7.6 | 7.979217 |
| 2 | 48.3 | 9.2 | 19.6 | 3.73 | 29.68524 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.602 | 0.9 | 1.80518 / 25.5 | element 1 |
| 2 | -27.274 | 1.44 | air |  |
| 3 | 124.07 | 1.2 | 1.49023 / 57.5 | element 2, asphere |
| 4 | 461.173 | 1.03 | air | asphere |
| 5 | 24.989 | 3.4 | 1.48749 / 70.4 | element 3 |
| 6 | -7.437 | d6 | air |  |
| 7 | -22 | 2.4 | 1.49023 / 57.5 | element 4, asphere |
| 8 | -11.598 | 1.91 | air | asphere |
| 9 | -6.083 | 1 | 1.713 / 53.9 | element 5 |
| 10 | -43.09 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -8.526163 | -6.890391E-04 | -3.878944E-06 | -4.825356E-07 | 1.091029E-10 |
| 4 | -0.281803 | 4.509014E-06 | 5.395135E-06 | 1.326543E-07 | 2.376744E-10 |
| 7 | -24.87527 | -2.11008E-04 | 3.546625E-05 | -1.266724E-06 | 2.289105E-08 |
| 8 | -10.164044 | -1.016392E-03 | 3.612525E-05 | -1.03134E-06 | 9.436932E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.9 | mm | 0.3 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 48.3 | mm | 0.3 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length of the long end comes out as 48.04 mm, 0.5 % less than printed; the printed space
  of 3.73 mm would have to be 3.71 mm. The number is left as printed.
- The formula of the patent has 1 - K c² r², so its K is 1 + K here.
- The patent prints A4 of surfaces 3 and 7 without a minus sign (6.890391 x 10^-4 and 2.110080 x
  10^-4). Embodiments 1 and 2 have nearly the same numbers with a minus sign, and only with it the
  lens is sharp at both positions. Read as negative.
- The table was read by an AI from the text of the patent and traced before it was taken.
