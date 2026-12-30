# Zoom lens, 5 elements, 29 to 48.5 mm, f/4.7 to 7.9

- lens: US5463499A/example-1
- source: US5463499A
- example: Example 1 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 48.5
- f_number: 4.7 to 7.9
- half_field_deg: 36 to 24
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 5
elements and 2 aspheric surfaces. The focal length is 29 to 48.5 mm at f/4.7 to 7.9, with a half
field of 36 to 24 degrees. The table gives 3 positions.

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
| 1 | 29 | 4.7 | 36 | 6.03 | 12.11 |
| 2 | 35 | 5.7 | 31.4 | 4.67 | 17.71 |
| 3 | 48.5 | 7.9 | 24 | 2.84 | 30.31 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.621 | 5 | 1.73077 / 40.5 | element 1, asphere |
| 2 | -22.148 | 0.1 | air |  |
| 3 | 24.706 | 3.54 | 1.53172 / 48.9 | element 2 |
| 4 | -5.355 | 2.84 | 1.80518 / 25.4 | element 3 |
| 5 | -9.087 | d5 | air |  |
| 6 | -66.142 | 2.1 | 1.58547 / 29.9 | element 4, asphere |
| 7 | -17.65 | 3.05 | air |  |
| 8 | -7.16 | 1.8 | 1.83481 / 42.7 | element 5 |
| 9 | -52.228 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.5769029E-04 | 3.0802121E-06 | -3.2510966E-08 |
| 6 | 0 | 1.7904943E-04 | 6.3433168E-07 | 4.0777362E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 12.11 | mm | 0.174 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 17.71 | mm | 0.21 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 30.31 | mm | 0.291 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
