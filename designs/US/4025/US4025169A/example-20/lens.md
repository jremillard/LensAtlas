# Camera lens, 11 elements, 1 mm, f/1.3

- lens: US4025169A/example-20
- source: US4025169A
- example: Example 20 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.3
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl Zeiss-Stiftung from the patent "High speed wide angle objective lens system".
It has 11 elements with spherical surfaces only. The focal length is 1 mm at f/1.3, with a half
field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.8191 | 0.138164 | 1.62299 / 58.06 | element 1 |
| 2 | 1.60408 | 0.398024 | air |  |
| 3 | 4.87862 | 0.332861 | 1.6425 / 57.94 | element 2 |
| 4 | -6.62313 | 0.336934 | air |  |
| 5 | 2.25473 | 0.141277 | 1.744 / 44.77 | element 3 |
| 6 | 0.79371 | 0.543265 | air |  |
| 7 | -1.38496 | 0.529119 | 1.62004 / 36.37 | element 4 |
| 8 | -2.7243 | 0.038339 | air |  |
| 9 | 10.56737 | 0.178584 | 1.6425 / 57.94 | element 5 |
| 10 | -3.64117 | 0.264594 | air |  |
| 11 | 1.59675 | 0.285969 | 1.7847 / 26.08 | element 6 |
| 12 | -56.84085 | 0.408633 | air |  |
| 13 | -10.07983 | 0.074812 | 1.80518 / 25.43 | element 7 |
| 14 | 1.33822 | 0.204165 | air |  |
| 15 | -9.53618 | 0.068505 | 1.7847 / 26.08 | element 8 |
| 16 | 1.18245 | 0.396121 | 1.713 / 53.85 | element 9 |
| 17 | -2.5394 | 0.002016 | air |  |
| 18 | 2.68615 | 0.209613 | 1.6425 / 57.94 | element 10 |
| 19 | -4.65915 | 0.002016 | air |  |
| 20 | 2.33476 | 0.184984 | 1.56384 / 60.82 | element 11 |
| 21 | -7.91351 | 1.53252 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 20 in text.md |
| bf | paraxial focus from the last surface |  | 1.53252 | mm | 0.001 | printed | Example 20 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space s45 (surface 10) is printed as 0.2654594 in the description and 0.264594 in the claim.
  The claim is right: with it the focal length is 1.00000 and the image distance 1.53253 (printed
  1.53252).
- Lengths are for a focal length of 1. The printed diameter of the entrance pupil is 0.770.
- The table was read by an AI from the text of the patent and traced before it was taken.
