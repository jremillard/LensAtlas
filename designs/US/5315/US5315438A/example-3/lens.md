# Zoom lens for a video camera, 8 elements, 7.5 to 20.25 mm, f/2.7

- lens: US5315438A/example-3
- source: US5315438A
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.5 to 20.25
- f_number: 2.7
- half_field_deg: 22.2 to 9.2
- wavelength_um: 0.5876
- reading: AI

## Description

A bright zoom lens by Olympus for a video camera or an electronic still camera. Four groups: a
positive one in front, a negative one that moves for zooming, a weak positive one, and a group
behind the stop that stands still. 8 elements, 2 aspheric surfaces. Behind it lie filters and the
cover plate of the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 7.5 | 2.7 | 22.2 | 0.763 | 0.765 | 9.663 | 1.0003 |
| 2 | 12.3 | 2.7 | 14.3 | 5.685 | 1.231 | 4.275 | 1.0006 |
| 3 | 20.25 | 2.7 | 9.2 | 9.592 | 0.686 | 0.913 | 1.0005 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.1628 | 0.8746 | 1.84666 / 23.78 | element 1 |
| 2 | 11.7181 | 0.2 | air |  |
| 3 | 12.1744 | 3.7183 | 1.69680 / 56.49 | element 2 |
| 4 | 312.3193 | d4 | air |  |
| 5 | 217.2879 | 0.7 | 1.69680 / 56.49 | element 3 |
| 6 | 7.8358 | 1.2561 | air |  |
| 7 | -28.9059 | 0.9997 | 1.61700 / 62.79 | element 4 |
| 8 | 10.206 | d8 | air |  |
| 9 | 11.2461 | 1.9897 | 1.84666 / 23.78 | element 5 |
| 10 | 43.9245 | d10 | air |  |
| 11 | infinity | 0.8003 | air | stop |
| 12 | 36.2985 | 2.499 | 1.72000 / 50.25 | element 6 |
| 13 | -10.5487 | 0.8211 | air | asphere |
| 14 | -4.2523 | 0.8653 | 1.80518 / 25.43 | element 7 |
| 15 | -19.4341 | 0.05 | air |  |
| 16 | 43.8965 | 3.2996 | 1.69350 / 53.23 | element 8 |
| 17 | -5.5041 | 10.41 | air | asphere |
| 18 | infinity | 1.2 | 1.51633 / 64.15 | filter or cover plate |
| 19 | infinity | 3.3 | 1.54771 / 62.83 | filter or cover plate |
| 20 | infinity | 0.375 | air |  |
| 21 | infinity | 0.45 | 1.51633 / 64.15 | filter or cover plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -5.4755E-04 | 3.5175E-05 | -7.512E-06 |
| 17 | 0 | 7.151E-04 | 2.7054E-06 | 1.0865E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.5 | mm | 0.2475 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 12.3 | mm | 0.4059 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 20.25 | mm | 0.6683 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths in the head of the table are rounded design values: the calculated ones are
  7.73, 12.45 and 19.65 mm. The image stays in one place at all three positions, which proves the
  table.
- The patent does not print the distance of the image. The last thickness is calculated: 1.000,
  1.001, 1.000 mm at the 3 positions. It stays the same, which supports the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
