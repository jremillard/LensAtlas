# Zoom lens for a video camera, 8 elements, 7 to 21 mm, f/2.59

- lens: US5315438A/example-5
- source: US5315438A
- example: Example 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7 to 21
- f_number: 2.59
- half_field_deg: 23.6 to 8.8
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
| 1 | 7 | 2.59 | 23.6 | 0.763 | 0.8 | 12.193 | 1.0001 |
| 2 | 12.1 | 2.59 | 14.6 | 6.908 | 1.543 | 5.305 | 1.0003 |
| 3 | 21 | 2.59 | 8.8 | 11.938 | 0.8 | 1.018 | 0.9998 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.439 | 0.8998 | 1.84666 / 23.78 | element 1 |
| 2 | 14.3787 | 0.3118 | air |  |
| 3 | 15.3025 | 3.6506 | 1.69680 / 56.49 | element 2 |
| 4 | 392.24 | d4 | air |  |
| 5 | 64.2719 | 0.7 | 1.69680 / 56.49 | element 3 |
| 6 | 9.0376 | 1.2095 | air |  |
| 7 | -25.8962 | 0.6998 | 1.61700 / 62.79 | element 4 |
| 8 | 10.5476 | d8 | air |  |
| 9 | 12.5906 | 1.5998 | 1.84666 / 23.78 | element 5 |
| 10 | 46.3284 | d10 | air |  |
| 11 | infinity | 0.7998 | air | stop |
| 12 | 47.137 | 1.3673 | 1.72000 / 50.25 | element 6 |
| 13 | -34.7454 | 0.6998 | air |  |
| 14 | -7.3337 | 0.7999 | 1.80518 / 25.43 | element 7, asphere |
| 15 | infinity | 0.03 | air |  |
| 16 | 29.2316 | 3.2412 | 1.69350 / 53.23 | element 8 |
| 17 | -5.2238 | 10.41 | air | asphere |
| 18 | infinity | 1.2 | 1.51633 / 64.15 | filter or cover plate |
| 19 | infinity | 3.3 | 1.54771 / 62.83 | filter or cover plate |
| 20 | infinity | 0.375 | air |  |
| 21 | infinity | 0.45 | 1.51633 / 64.15 | filter or cover plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | -1.6764E-03 | -3.8003E-05 | -9.3538E-06 |
| 17 | 0 | 1.3601E-04 | 7.0434E-07 | 5.0752E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7 | mm | 0.231 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 12.1 | mm | 0.3993 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 21 | mm | 0.693 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths in the head of the table are rounded design values: the calculated ones are
  7.21, 12.13 and 20.37 mm. The image stays in one place at all three positions, which proves the
  table.
- The patent does not print the distance of the image. The last thickness is calculated: 1.000,
  1.000, 1.000 mm at the 3 positions. It stays the same, which supports the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
