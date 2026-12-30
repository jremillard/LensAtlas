# Zoom lens with image stabilizer, 36 to 192 mm, example 1

- lens: US5623364A/example-1
- source: US5623364A
- example: Example 1 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.1 to 192.3
- f_number: 4.3 to 5.6
- half_field_deg: 30.93 to 6.42
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vibration-proof optical system". It has 15
elements with spherical surfaces only. The focal length is 36.1 to 192.3 mm at f/4.3 to 5.6, with a
half field of 30.93 to 6.42 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36.1 | 4.3 | 30.93 | 1 | 25.7115 | 9.7906 | 7 | 40.00658 |
| 2 | 82 | 5 | 14.78 | 22.2337 | 14.2204 | 4.0221 | 22.2692 | 40.00746 |
| 3 | 192.3 | 5.6 | 6.42 | 36.9034 | 1 | 1 | 35.5852 | 40.00993 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.4094 | 1.2 | 1.80518 / 25.43 | element 1 |
| 2 | 63.6333 | 7.5 | 1.497 / 81.61 | element 2 |
| 3 | -297.8087 | 0.2 | air |  |
| 4 | 45.1987 | 5.652 | 1.617 / 62.79 | element 3 |
| 5 | 118.4849 | d5 | air |  |
| 6 | 87.9833 | 1.2 | 1.804 / 46.57 | element 4 |
| 7 | 17.9732 | 5.848 | air |  |
| 8 | -36.315 | 1.2 | 1.7725 / 49.66 | element 5 |
| 9 | 739.2518 | 0.2 | air |  |
| 10 | 33.8963 | 4.528 | 1.80518 / 25.43 | element 6 |
| 11 | -46.9633 | 1.457 | air |  |
| 12 | -32.6297 | 1.2 | 1.7725 / 49.66 | element 7 |
| 13 | 80.5582 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 94.4482 | 2.99 | 1.713 / 53.84 | element 8 |
| 16 | -72.5901 | 0.2 | air |  |
| 17 | 29.1466 | 3.975 | 1.50378 / 66.81 | element 9 |
| 18 | -96.2646 | 1.044 | air |  |
| 19 | -48.154 | 1.2 | 1.80518 / 25.43 | element 10 |
| 20 | 123.8118 | d20 | air |  |
| 21 | 111.9918 | 3.172 | 1.74 / 28.29 | element 11 |
| 22 | -73.3049 | 4.012 | air |  |
| 23 | 33.5463 | 1.2 | 1.80518 / 25.43 | element 12 |
| 24 | 19.8208 | 2.584 | air |  |
| 25 | 79.3901 | 2.978 | 1.48749 / 70.2 | element 13 |
| 26 | -152.9729 | 2.32 | air |  |
| 27 | 19.4257 | 2.394 | 1.53996 / 59.57 | element 14 |
| 28 | 20.7191 | d28 | air |  |
| 29 | 222.3984 | 10 | 1.83481 / 42.72 | element 15 |
| 30 | 187.4712 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1 | mm | 0.144 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 82 | mm | 0.328 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 192.3 | mm | 0.769 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints r29 = -222.3984. With +222.3984 the three printed focal lengths follow and the
  image stays 40.0 behind the last surface, as in the other two examples (example 2 has a plus sign
  there); with the printed sign the focal lengths come out as 56, 128 and 299 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
