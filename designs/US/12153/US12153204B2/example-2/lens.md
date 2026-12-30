# Endoscope objective, 6 elements, 1 to 0.967 mm, f/7.5 to 12.5

- lens: US12153204B2/example-2
- source: US12153204B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 0.967
- f_number: 7.5 to 12.5
- half_field_deg: 66.45 to 66.9
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by FUJIFILM Corporation from the patent "Objective lens for endoscope and
endoscope". It has 6 elements and two aspheric surfaces. The focal length is 1 to 0.967 mm at f/7.5
to 12.5, with a half field of 66.45 to 66.9 degrees. A lens group inside moves to focus from far to
near. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d8 | d11 |
|---|---|---|---|---|---|---|
| 1 | 1 | 7.5 | 66.45 | 15.223 | 0.689 | 0.392 |
| 2 | 0.967 | 12.5 | 66.9 | 2.537 | 0.355 | 0.726 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.691 | 0.355 | 1.88202 / 37.2 | element 1, asphere |
| 2 | 0.673 | 0.565 | air | asphere |
| 3 | -5.814 | 0.532 | 1.883 / 40.8 | element 2 |
| 4 | 0.962 | 1.137 | 1.74 / 28.3 | element 3 |
| 5 | -2.8713 | 0.146 | air |  |
| 6 | infinity | 0.086 | air | stop |
| 7 | -5.299 | 0.763 | 1.497 / 81.5 | element 4 |
| 8 | -1.067 | d8 | air |  |
| 9 | -18.047 | 0.924 | 1.618 / 63.3 | element 5 |
| 10 | -1.084 | 0.406 | 1.85896 / 22.7 | element 6 |
| 11 | -2.0798 | d11 | air |  |
| 12 | infinity | 3.248 | 1.5592 / 53.9 | plane plate |
| 13 | infinity | 0.304 | 1.51633 / 64.1 | plane plate |
| 14 | infinity | 0.051 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.4745937E-01 | -2.0620125E-01 | 1.2199511E-01 | -2.2199092E-02 |
| 2 | 0 | -1.9571303E-01 | 9.7477283E-01 | -3.0360557E+00 | 5.9481829E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 0.967 | mm | 0.004 | printed | Table 5 in text.md |
| bf_1 | paraxial image distance from the last surface of the table | position 1 | 0.051 | mm | 0.015 | printed | Table 4 in text.md |
| bf_2 | paraxial image distance from the last surface of the table | position 2 | 0.051 | mm | 0.015 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first position is focused on the farthest point, the second on the nearest point.
- Half image height as printed: 1.393 mm.
- The patent uses the surface formula with KA in the place of 1 plus the usual conic constant. KA is
  1 for all surfaces, so the usual constant is 0.
- The table was read by an AI from the text of the patent and traced before it was taken.
