# Zoom lens, 4 elements, 39.33 to 82 mm, f/4.6 to 9.5

- lens: US5805352A/example-5
- source: US5805352A
- example: Example 5 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 82
- f_number: 4.6 to 9.5
- half_field_deg: 28.8 to 14.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system having two lens units".
It has 4 elements and 4 aspheric surfaces. The focal length is 39.33 to 82 mm at f/4.6 to 9.5, with
a half field of 28.8 to 14.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent uses P for 1 + K; its P is reduced by 1 here.

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 39.33 | 4.6 | 28.8 | 15.726 | 7.49 |
| 2 | 56.8 | 6.6 | 20.85 | 7.642 | 25.18 |
| 3 | 82 | 9.5 | 14.8 | 2.048 | 50.71 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.6731 | 8.1577 | 1.65446 / 33.62 | element 1, asphere |
| 2 | 22.4632 | 11.949 | 1.52542 / 64.55 | element 2 |
| 3 | -16.6693 | 1 | air | asphere |
| 4 | infinity | d4 | air | stop |
| 5 | -61.0458 | 2.9377 | 1.54869 / 45.55 | element 3, asphere |
| 6 | -28.5374 | 4.8461 | air | asphere |
| 7 | -11.1475 | 1.5 | 1.51633 / 64.15 | element 4 |
| 8 | -157.8762 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -11.9084 | -4.1878E-05 | 5.1815E-08 | -3.1952E-09 | 1.9161E-11 |
| 3 | 0 | -8.9434E-06 | 1.7428E-06 | -9.1947E-08 | 1.8648E-09 |
| 5 | -4.0045 | 3.8524E-05 | 1.8702E-06 | -3.6648E-08 | 1.6297E-10 |
| 6 | 0 | -1.7517E-06 | 1.194E-06 | -1.922E-08 | 1.2961E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | Example 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.49 | mm | 0.05 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 56.8 | mm | 0.227 | printed | Example 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 25.18 | mm | 0.05 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 82 | mm | 0.328 | printed | Example 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 50.71 | mm | 0.05 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces d stand one line apart from the radii in the text of the patent; they are numbered with
  the radii here.
- The table was read by an AI from the text of the patent and traced before it was taken.
