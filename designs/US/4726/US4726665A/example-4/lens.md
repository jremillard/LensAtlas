# Zoom lens, 7 elements, 36.15 to 68 mm, f/3.5 to 4.5

- lens: US4726665A/example-4
- source: US4726665A
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.15 to 68
- f_number: 3.5 to 4.5
- half_field_deg: 32.2 to 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact wide-angle zoom lens".
It has 7 elements and one aspheric surface. The focal length is 36.15 to 68 mm at f/3.5 to 4.5, with
a half field of 32.2 to 17.4 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 36.15 | 3.5 | 32.2 | 37.795 | 1 | 37.993371 |
| 2 | 68 | 4.5 | 17.4 | 1.1 | 16.815 | 37.986219 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 274.724 | 1.8 | 1.834 / 37.2 | element 1 |
| 2 | 21.981 | 3.79 | air |  |
| 3 | 28.667 | 5.792 | 1.80518 / 25.4 | element 2, asphere |
| 4 | 80.387 | d4 | air |  |
| 5 | 29.105 | 3.494 | 1.734 / 51.5 | element 3 |
| 6 | -693.812 | 2 | air |  |
| 7 | 18.841 | 3.918 | 1.67003 / 47.3 | element 4 |
| 8 | 72.423 | 0.702 | air |  |
| 9 | -428.538 | 3.473 | 1.80518 / 25.4 | element 5 |
| 10 | 15.163 | 5.559 | air |  |
| 11 | 153.119 | 2.558 | 1.5927 / 35.3 | element 6 |
| 12 | -36.48 | d12 | air |  |
| 13 | -1776.573 | 2 | 1.51633 / 64.1 | element 7 |
| 14 | 236.157 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | -0.34763 | 1.3675E-06 | -1.3077E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.15 | mm | 0.145 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38 | mm | 0.152 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38 | mm | 0.152 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
