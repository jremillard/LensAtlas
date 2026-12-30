# Zoom lens, 6 elements, 38 to 105 mm, f/4.6 to 9.2

- lens: US5666233A/example-2
- source: US5666233A
- example: Example 2 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38 to 105
- f_number: 4.6 to 9.2
- half_field_deg: 29.6 to 11.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two-unit zoom lens system having a high
zoom ratio". It has 6 elements and 3 aspheric surfaces. The focal length is 38 to 105 mm at f/4.6 to
9.2, with a half field of 29.6 to 11.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 38 | 4.6 | 29.6 | 15.327 | 7.8 |
| 2 | 63.2 | 6.5 | 18.85 | 7.267 | 30 |
| 3 | 105 | 9.2 | 11.6 | 2.429 | 66.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.59 | 2 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 43.855 | 3 | air |  |
| 3 | -132.968 | 2.1 | 1.80518 / 25.43 | element 2 |
| 4 | 72.436 | 7.7 | 1.51633 / 64.15 | element 3 |
| 5 | -23.218 | 0.2 | air |  |
| 6 | -54.077 | 2.4 | 1.60311 / 60.7 | element 4 |
| 7 | -19.279 | 1 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -92.172 | 3 | 1.5927 / 35.29 | element 5, asphere |
| 10 | -30.01 | 5.1 | air |  |
| 11 | -12.96 | 1.8 | 1.741 / 52.68 | element 6, asphere |
| 12 | -386.119 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -7.5532E-05 | -2.8491E-07 | -4.3461E-09 | 3.8288E-11 |
| 9 | 0 | 2.5091E-05 | 1.9124E-07 | -3.6975E-11 | -3.5144E-12 |
| 11 | 0 | 1.477E-05 | -7.4548E-08 | 1.0298E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.8 | mm | 0.228 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 63.2 | mm | 0.253 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30 | mm | 0.3792 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 66.8 | mm | 0.63 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent text prints radius 2 as 42.8550. With 43.8550, one digit changed, the three focal
  lengths are 38.000, 63.202 and 105.000 and all three back focal distances agree; with 42.8550 the
  focal lengths are 1.6 to 3.6 % too long.
- The table was read by an AI from the text of the patent and traced before it was taken.
