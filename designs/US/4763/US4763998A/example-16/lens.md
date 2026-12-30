# Zoom lens, 15 elements, 1 to 7.6 mm, f/1.45 to 1.97

- lens: US4763998A/example-16
- source: US4763998A
- example: Numerical Example 16 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 1.45 to 1.97
- half_field_deg: 26.7 to 3.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 15 elements with
spherical surfaces only. The focal length is 1 to 7.6 mm at f/1.45 to 1.97, with a half field of
26.7 to 3.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.45 | 26.7 | 0.169 | 4.734 | 0.467 | 0.5950627 |
| 2 | 2.48 | not given | not given | 1.516 | 2.812 | 1.042 | 0.5954996 |
| 3 | 7.6 | 1.97 | 3.8 | 2.454 | 0.803 | 2.114 | 0.5937476 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.0182 | 0.2155 | 1.80518 / 25.4 | element 1 |
| 2 | 3.6301 | 0.7182 | 1.60311 / 60.7 | element 2 |
| 3 | -466.7563 | 0.0135 | air |  |
| 4 | 4.0205 | 0.5746 | 1.6968 / 55.5 | element 3 |
| 5 | 32.3816 | d5 | air |  |
| 6 | infinity | 0.0988 | 1.7725 / 49.6 | element 4 |
| 7 | 1.6411 | 0.4182 | air |  |
| 8 | -2.2175 | 0.0898 | 1.7725 / 49.6 | element 5 |
| 9 | 1.8445 | 0.404 | 1.84666 / 23.9 | element 6 |
| 10 | -39.4252 | d10 | air |  |
| 11 | 29.6558 | 0.1257 | 1.84666 / 23.9 | element 7 |
| 12 | 3.4178 | 0.808 | 1.6935 / 53.2 | element 8 |
| 13 | -3.4184 | 0.0135 | air |  |
| 14 | 3.7126 | 0.4489 | 1.7725 / 49.6 | element 9 |
| 15 | -172.6061 | d15 | air |  |
| 16 | infinity | 0.3477 | air | stop |
| 17 | -2.5609 | 0.1077 | 1.6968 / 55.5 | element 10 |
| 18 | -20.1238 | 0.889 | air |  |
| 19 | -12.0853 | 0.404 | 1.64769 / 33.8 | element 11 |
| 20 | -2.49 | 0.655 | air |  |
| 21 | -15.712 | 0.0898 | 1.84666 / 23.9 | element 12 |
| 22 | 1.8773 | 0.1622 | air |  |
| 23 | 5.8664 | 0.3591 | 1.48749 / 70.2 | element 13 |
| 24 | -2.0975 | 0.0135 | air |  |
| 25 | 1.8748 | 0.404 | 1.48749 / 70.2 | element 14 |
| 26 | -9.4738 | 0.4489 | air |  |
| 27 | infinity | 0.5387 | 1.51633 / 64.1 | element 15 |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical Example 16 in text.md |
| f_2 | focal length | position 2 | 2.48 | mm | 0.00992 | printed | Numerical Example 16 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.0304 | printed | Numerical Example 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 12: the patent prints 2.4178. With 3.4178 all three focal lengths follow to 0.2 % and the
  image stays in place to 0.002; example 17, almost the same lens, has 3.2585.
- The table was read by an AI from the text of the patent and traced before it was taken.
