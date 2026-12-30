# Zoom lens for a video camera, 8 elements, 7.73 to 19.65 mm, f/2.59 to 2.58

- lens: US5315438A/example-13
- source: US5315438A
- example: Example 13, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.73 to 19.65
- f_number: 2.59 to 2.58
- half_field_deg: 22.2 to 8.8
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
| 1 | 7.73 | 2.59 | 22.2 | 0.763 | 0.8 | 9.172 | 1.1599 |
| 2 | 12.3 | 2.58 | 14.3 | 5.363 | 2.004 | 3.369 | 1.1596 |
| 3 | 19.65 | 2.58 | 8.8 | 9.032 | 0.804 | 0.9 | 1.1597 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.3158 | 0.9005 | 1.84666 / 23.78 | element 1 |
| 2 | 9.0397 | 0.17 | air |  |
| 3 | 9.2519 | 3.7 | 1.69680 / 56.49 | element 2 |
| 4 | 38.9675 | d4 | air |  |
| 5 | 85162.0655 | 0.7 | 1.69680 / 56.49 | element 3 |
| 6 | 6.3798 | 0.8452 | air |  |
| 7 | 19.3149 | 0.8 | 1.61700 / 62.79 | element 4 |
| 8 | 9.3413 | d8 | air |  |
| 9 | 7.5749 | 1.5007 | 1.84666 / 23.78 | element 5 |
| 10 | 9.8823 | d10 | air |  |
| 11 | infinity | 0.77 | air | stop |
| 12 | 4.3403 | 2.765 | 1.72000 / 50.25 | element 6, asphere |
| 13 | -50.8174 | 0.03 | air |  |
| 14 | 6.2689 | 0.6121 | 1.80518 / 25.43 | element 7 |
| 15 | 2.5304 | 0.316 | air | asphere |
| 16 | 3.2764 | 1.8 | 1.69350 / 53.23 | element 8 |
| 17 | 4.7721 | 1.3698 | air |  |
| 18 | infinity | 1.2 | 1.51633 / 64.15 | filter or cover plate |
| 19 | infinity | 3.3 | 1.54771 / 62.83 | filter or cover plate |
| 20 | infinity | 0.375 | air |  |
| 21 | infinity | 0.45 | 1.51633 / 64.15 | filter or cover plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -7.8146E-04 | -4.2378E-05 | -6.8941E-06 |
| 15 | 0 | 2.1788E-04 | 2.1953E-04 | -1.5642E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.73 | mm | 0.2551 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 12.3 | mm | 0.4059 | printed | lens table of Example 13 in text.md |
| f_3 | focal length | position 3 | 19.65 | mm | 0.6484 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 8000 for the thickness of element 4 (surface 7). The decimal point is lost: it
  is 0.8000. With it the image stays in one place, 1.16 mm behind the last plate, as in examples 9,
  10 and 12.
- The focal lengths in the head of the table are rounded design values: the calculated ones are
  7.73, 12.45 and 19.65 mm. The image stays in one place at all three positions, which proves the
  table.
- The patent does not print the distance of the image. The last thickness is calculated: 1.160,
  1.160, 1.160 mm at the 3 positions. It stays the same, which supports the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
