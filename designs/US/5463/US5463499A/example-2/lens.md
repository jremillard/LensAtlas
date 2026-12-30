# Zoom lens, 5 elements, 29 to 48.5 mm, f/4.7 to 7.9

- lens: US5463499A/example-2
- source: US5463499A
- example: Example 2 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 48.5
- f_number: 4.7 to 7.9
- half_field_deg: 36 to 24.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 5
elements and 2 aspheric surfaces. The focal length is 29 to 48.5 mm at f/4.7 to 7.9, with a half
field of 36 to 24.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d9 |
|---|---|---|---|---|---|
| 1 | 29 | 4.7 | 36 | 6.03 | 12.16 |
| 2 | 35 | 5.7 | 31.5 | 4.64 | 17.78 |
| 3 | 48.5 | 7.9 | 24.1 | 2.77 | 30.45 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.014 | 5.69 | 1.58913 / 61.2 | element 1, asphere |
| 2 | -22.672 | 0.1 | air |  |
| 3 | 19.72 | 3.26 | 1.53172 / 48.9 | element 2 |
| 4 | -5.724 | 3 | 1.80518 / 25.4 | element 3 |
| 5 | -9.926 | d5 | air |  |
| 6 | -45.87 | 2.23 | 1.58547 / 29.9 | element 4, asphere |
| 7 | -15.519 | 2.95 | air |  |
| 8 | -7.032 | 1.5 | 1.83481 / 42.7 | element 5 |
| 9 | -44.7 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.2476019E-04 | 2.6422229E-06 | -2.3612453E-08 |
| 6 | 0 | 1.6558446E-04 | 1.2079021E-06 | 3.7475794E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 12.16 | mm | 0.174 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 17.78 | mm | 0.21 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 30.45 | mm | 0.291 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
