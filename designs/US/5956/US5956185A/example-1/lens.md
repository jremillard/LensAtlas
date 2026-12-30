# Zoom lens, 10 elements, 39.105 to 86.988 mm, f/2.9 to 5.75

- lens: US5956185A/example-1
- source: US5956185A
- example: First example, TABLE 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39.105 to 86.988
- f_number: 2.9 to 5.75
- half_field_deg: 29.12 to 13.78
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact camera zoom lens system".
It has 10 elements and 1 aspheric surface. The focal length is 39.105 to 86.988 mm at f/2.9 to 5.75,
with a half field of 29.12 to 13.78 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d18 |
|---|---|---|---|---|---|---|
| 1 | 39.105 | 2.9 | 29.12 | 5.3021 | 15.6321 | 7.497 |
| 2 | 86.988 | 5.75 | 13.78 | 18.8355 | 1 | 52.069 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.337 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | -44.822 | 0.1 | air |  |
| 3 | 955.2 | 2.24 | 1.56907 / 71.3 | element 2 |
| 4 | -35.205 | d4 | air |  |
| 5 | -26.633 | 0.8 | 1.63854 / 55.45 | element 3 |
| 6 | 10.233 | 3.83 | 1.81474 / 37.03 | element 4 |
| 7 | 84.706 | 3.01 | air | asphere |
| 8 | 168.981 | 5.5 | 1.64 / 60.15 | element 5 |
| 9 | -30.203 | 0.12 | air |  |
| 10 | -93.125 | 4.64 | 1.56907 / 71.3 | element 6 |
| 11 | -11.685 | 1.21 | 1.84666 / 23.78 | element 7 |
| 12 | -19.154 | d12 | air |  |
| 13 | -116.015 | 2.21 | 1.84666 / 23.78 | element 8 |
| 14 | -40.535 | 0.12 | air |  |
| 15 | -304.332 | 1.2 | 1.63854 / 55.45 | element 9 |
| 16 | 42.413 | 7.59 | air |  |
| 17 | -20.07 | 1.2 | 1.7725 / 49.62 | element 10 |
| 18 | -58.834 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -38.39082604 | 5.44261227E-05 | 3.026266984E-08 | 1.592650344E-09 | -3.490673624E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.105 | mm | 0.156 | printed | First example, TABLE 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.497 | mm | 0.23463 | printed | First example, TABLE 1 in text.md |
| f_2 | focal length | position 2 | 86.988 | mm | 0.348 | printed | First example, TABLE 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 52.069 | mm | 0.521928 | printed | First example, TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it between the first and the second lens group and lets it move with the
  second one, but the table does not have it. The first surface of the second group is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
