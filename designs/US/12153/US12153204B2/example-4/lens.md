# Endoscope objective, 10 elements, 1 to 0.935 mm, f/9.17 to 12.47

- lens: US12153204B2/example-4
- source: US12153204B2
- example: Example 4, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 0.935
- f_number: 9.17 to 12.47
- half_field_deg: 61.9 to 65.6
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by FUJIFILM Corporation from the patent "Objective lens for endoscope and
endoscope". It has 10 elements with spherical surfaces only. The focal length is 1 to 0.935 mm at
f/9.17 to 12.47, with a half field of 61.9 to 65.6 degrees. A lens group inside moves to focus from
far to near. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 1 | 9.17 | 61.9 | 13.661 | 0.748 | 0.643 |
| 2 | 0.935 | 12.47 | 65.6 | 1.801 | 0.678 | 0.714 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.354 | 1.88299 / 40.78 | element 1 |
| 2 | 1.101 | 0.579 | air |  |
| 3 | infinity | 0.304 | 2.001 / 29.13 | plane plate |
| 4 | infinity | 0.364 | air |  |
| 5 | -4.092 | 0.486 | 1.79887 / 47.85 | element 2 |
| 6 | -1.372 | 0.822 | 1.43875 / 94.66 | element 3 |
| 7 | -1.58 | d7 | air |  |
| 8 | -1.857 | 0.415 | 1.755 / 52.32 | element 4 |
| 9 | 1.967 | d9 | air |  |
| 10 | infinity | 0.068 | air | stop |
| 11 | 1.006 | 0.618 | 1.57968 / 40.06 | element 5 |
| 12 | -0.674 | 0.253 | 1.90094 / 37.91 | element 6 |
| 13 | -3.002 | 0.81 | air |  |
| 14 | 3.268 | 0.921 | 1.43875 / 94.66 | element 7 |
| 15 | -7.612 | 0.101 | air |  |
| 16 | 2.003 | 0.78 | 1.43875 / 94.66 | element 8 |
| 17 | -1.037 | 0.354 | 1.95227 / 32.77 | element 9 |
| 18 | -2.703 | 1.255 | air |  |
| 19 | infinity | 1.619 | 1.88299 / 40.78 | plane plate |
| 20 | infinity | 1.619 | 1.88299 / 40.78 | plane plate |
| 21 | infinity | 0.405 | 1.47144 / 65.41 | element 10 |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 10 in text.md |
| f_2 | focal length | position 2 | 0.935 | mm | 0.004 | printed | Table 10 in text.md |
| bf_1 | paraxial image distance from the last surface of the table | position 1 | 0.405 | mm | 0.015 | printed | Table 9 in text.md |
| bf_2 | paraxial image distance from the last surface of the table | position 2 | 0.405 | mm | 0.015 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first position is focused on the farthest point, the second on the nearest point.
- Half image height as printed: 1.105 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
