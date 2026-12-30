# Zoom lens for a video camera, 8 elements, 10 to 27 mm, f/2.7

- lens: US5315438A/example-4
- source: US5315438A
- example: Example 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 27
- f_number: 2.7
- half_field_deg: 22.2 to 9.1
- wavelength_um: 0.5876
- reading: AI

## Description

A bright zoom lens by Olympus for a video camera or an electronic still camera. Four groups: a
positive one in front, a negative one that moves for zooming, a weak positive one, and a group
behind the stop that stands still. 8 elements, 1 aspheric surface. Behind it lie filters and the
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
| 1 | 10 | 2.7 | 22.2 | 1.017 | 0.8 | 12.738 | 1.1601 |
| 2 | 16.4 | 2.7 | 14.3 | 7.564 | 1.494 | 5.497 | 1.1603 |
| 3 | 27 | 2.7 | 9.1 | 12.755 | 0.8 | 1 | 1.1601 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.0477 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 15.2475 | 0.2723 | air |  |
| 3 | 16.0036 | 3.8 | 1.69680 / 56.49 | element 2 |
| 4 | 251.1725 | d4 | air |  |
| 5 | -252.1226 | 0.7 | 1.69680 / 56.49 | element 3 |
| 6 | 8.7139 | 1.6279 | air |  |
| 7 | -26.4005 | 0.7 | 1.61700 / 62.79 | element 4 |
| 8 | 27.9728 | d8 | air |  |
| 9 | 17.0417 | 1.85 | 1.84666 / 23.78 | element 5 |
| 10 | 104.0642 | d10 | air |  |
| 11 | infinity | 0.8 | air | stop |
| 12 | 35.418 | 2.0146 | 1.75500 / 52.33 | element 6 |
| 13 | -16.7116 | 0.7313 | air |  |
| 14 | -6.394 | 0.8 | 1.80518 / 25.43 | element 7 |
| 15 | -25.9308 | 0.5085 | air |  |
| 16 | -214.8578 | 3.1005 | 1.69350 / 53.23 | element 8 |
| 17 | -7.05 | 13.88 | air | asphere |
| 18 | infinity | 1.6 | 1.51633 / 64.15 | filter or cover plate |
| 19 | infinity | 4.4 | 1.54771 / 62.83 | filter or cover plate |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.6 | 1.51633 / 64.15 | filter or cover plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A8 |
|---|---|---|---|
| 17 | 0 | 2.183E-04 | 2.2491E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.33 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 16.4 | mm | 0.5412 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 27 | mm | 0.891 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 0.22491E-7 for A8 of surface 17. It is 0.22491E-6: with it the blur on the axis
  at full aperture falls from 0.4 mm to about 0.01 mm at all three positions, and oblique points get
  sharp too.
- The focal lengths in the head of the table are rounded design values: the calculated ones are
  10.31, 16.61 and 26.20 mm. The image stays in one place at all three positions, which proves the
  table.
- The patent does not print the distance of the image. The last thickness is calculated: 1.160,
  1.160, 1.160 mm at the 3 positions. It stays the same, which supports the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
