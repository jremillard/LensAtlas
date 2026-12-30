# Magnifier, 7 elements, 25.71 to 60.61 mm, f/4.3 to 1.8

- lens: US6124985A/embodiment-3
- source: US6124985A
- example: Embodiment 3 (table 3) in text.md
- type: magnifier
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 25.71 to 60.61
- f_number: 4.3 to 1.8
- half_field_deg: 15.5
- wavelength_um: 0.5876
- reading: AI

## Description

A magnifier by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom magnifier". It has 7
elements and 3 aspheric surfaces. The focal length is 25.71 to 60.61 mm at f/4.3 to 1.8, with a half
field of 15.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | d13 |
|---|---|---|---|---|---|---|
| 1 | 60.61 | 4.3 | 15.5 | 17.62 | 2.92 | 40.25 |
| 2 | 25.71 | 1.8 | 15.5 | 8.15 | 12.39 | 37.19 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.752 | 3 | 1.60311 / 60.7 | element 1 |
| 2 | -206.142 | d2 | air |  |
| 3 | -16.5 | 1.5 | 1.804 / 46.6 | element 2 |
| 4 | 46.419 | 1.18 | air |  |
| 5 | -45 | 1.5 | 1.49176 / 57.4 | element 3, asphere |
| 6 | 43.832 | d6 | air |  |
| 7 | 85.928 | 8.8 | 1.49176 / 57.4 | element 4, asphere |
| 8 | -27.247 | 0.2 | air | asphere |
| 9 | -508.76 | 3.5 | 1.80518 / 25.4 | element 5 |
| 10 | 45 | 11.6 | 1.6516 / 58.5 | element 6 |
| 11 | -45 | 0.2 | air |  |
| 12 | 49.069 | 11.5 | 1.6516 / 58.5 | element 7 |
| 13 | -135.62 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0 | 9.835E-05 | 0 |
| 7 | 0 | -8.168E-06 | 2.454E-09 |
| 8 | 0 | 4.822E-06 | 8.747E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 60.61 | mm | 0.242 | printed | Embodiment 3 (table 3) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 40.25 | mm | 0.36366 | printed | Embodiment 3 (table 3) in text.md |
| f_2 | focal length | position 2 | 25.71 | mm | 0.103 | printed | Embodiment 3 (table 3) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 37.19 | mm | 0.15426 | printed | Embodiment 3 (table 3) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 087470 x 10^-9 for A6 of surface 8. The decimal point is lost: it is 0.87470 x
  10^-9.
- The patent prints magnifications of 5.12 and 10.72.
- The table was read by an AI from the text of the patent and traced before it was taken.
