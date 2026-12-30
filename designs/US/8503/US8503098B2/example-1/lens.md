# Projection zoom lens, 9 elements, 0.9956 to 1.0952 mm, f/1.7 to 1.78

- lens: US8503098B2/example-1
- source: US8503098B2
- example: Example 1, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 0.9956 to 1.0952
- f_number: 1.7 to 1.78
- half_field_deg: 28.95 to 26.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display apparatus". It has 9 elements with 2 aspheric surfaces. The focal length is 0.9956 to 1.0952
mm at f/1.7 to 1.78, with a half field of 28.95 to 26.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/1.7 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d16 | d21 | object distance |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.9956 | 1.7 | 28.95 | 1.3528 | 0.3729 | 0.0386 | 0.002566806 | 162.47 |
| 2 | not given | not given | not given | 1.2129 | 0.3926 | 0.1588 | 0.002256932 | 162.47 |
| 3 | 1.0952 | 1.78 | 26.7 | 1.082 | 0.4242 | 0.2581 | 0.002029588 | 162.47 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.525 | 0.2321 | 1.491 / 57.5 | asphere |
| 2 | -192.489 | 0.2732 | air | asphere |
| 3 | 14.109 | 0.0928 | 1.51633 / 64.1 |  |
| 4 | 1.407 | d4 | air |  |
| 5 | 6.154 | 0.1749 | 1.80518 / 25.4 |  |
| 6 | 471.932 | 1.0556 | air |  |
| 7 | infinity | 0.3095 | air |  |
| 8 | 1.507 | 0.2789 | 1.63854 / 55.4 |  |
| 9 | -21.173 | d9 | air |  |
| 10 | 1.58 | 0.077 | 1.51633 / 64.1 |  |
| 11 | 0.926 | 0.6387 | air |  |
| 12 | -0.82 | 0.1006 | 1.80518 / 25.4 |  |
| 13 | 3.855 | 0.379 | 1.60311 / 60.6 |  |
| 14 | -1.178 | 0.0155 | air |  |
| 15 | 7.639 | 0.2926 | 1.67003 / 47.3 |  |
| 16 | -2.125 | d16 | air |  |
| 17 | 2.807 | 0.2406 | 1.67003 / 47.3 |  |
| 18 | -11.988 | 0.5957 | air |  |
| 19 | infinity | 1.5241 | 1.51633 / 64.1 | plane plate |
| 20 | infinity | 0.147 | 1.45846 / 67.9 | plane plate |
| 21 | infinity | d21 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.082237E-01 | 1.758484E-01 | 2.101824E-03 | -6.714115E-02 | -3.023992E-02 | 2.847831E-02 | 1.791367E-02 | -9.394978E-03 |
| 2 | 0 | 1.185776E-01 | 1.447293E-01 | 5.545868E-02 | -2.244391E-02 | -2.763185E-02 | -2.720823E-02 | -8.329509E-03 | 3.995375E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.9956 | mm | 0.00398 | printed | Table 1 |
| f_3 | focal length | position 3 | 1.0952 | mm | 0.00438 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
