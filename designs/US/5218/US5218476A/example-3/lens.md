# Zoom lens, 12 elements, 28.9 to 77.5 mm, f/4 to 8.9

- lens: US5218476A/example-3
- source: US5218476A
- example: Example 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 77.5
- f_number: 4 to 8.9
- half_field_deg: 36.6 to 15.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 12 elements and 2
aspheric surfaces. The focal length is 28.9 to 77.5 mm at f/4 to 8.9, with a half field of 36.6 to
15.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 | d22 |
|---|---|---|---|---|---|---|
| 1 | 28.9 | 4 | 36.6 | 3.1 | 9.05 | 8.11 |
| 2 | 50 | 6.5 | 23.1 | 7.72 | 4.43 | 26.36 |
| 3 | 77.5 | 8.9 | 15.5 | 10.08 | 2.06 | 50.07 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -67 | 1.5 | 1.834 / 37.2 | element 1 |
| 2 | 30 | 0.26 | air |  |
| 3 | 32.773 | 6.11 | 1.6968 / 55.5 | element 2 |
| 4 | -39.175 | 0.1 | air |  |
| 5 | 185.825 | 1.91 | 1.6968 / 55.5 | element 3 |
| 6 | -214.933 | d6 | air |  |
| 7 | -24.815 | 1.2 | 1.83481 / 42.7 | element 4 |
| 8 | 10.8 | 5.51 | 1.80518 / 25.4 | element 5 |
| 9 | 171.253 | 0.87 | air |  |
| 10 | -88.087 | 1.4 | 1.49176 / 57.4 | element 6, asphere |
| 11 | -55.625 | 1.32 | air |  |
| 12 | 15.256 | 6.7 | 1.48749 / 70.2 | element 7 |
| 13 | -10.305 | 1.5 | 1.80518 / 25.4 | element 8 |
| 14 | -32.883 | 0.42 | air |  |
| 15 | 2240.567 | 2.2 | 1.73077 / 40.5 | element 9 |
| 16 | -17.925 | d16 | air | asphere |
| 17 | -47.132 | 3.1 | 1.80518 / 25.4 | element 10 |
| 18 | -19.003 | 1.97 | air |  |
| 19 | -25.034 | 1.3 | 1.8061 / 40.9 | element 11 |
| 20 | 192.956 | 4.51 | air |  |
| 21 | -10 | 1.4 | 1.7725 / 49.6 | element 12 |
| 22 | -27.468 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -3.0610322E-05 | 1.730828E-08 | 1.781947E-09 |
| 16 | 0 | 4.0322927E-05 | 1.458405E-07 | 7.6957961E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.11 | mm | 0.1734 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26.36 | mm | 0.3 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 77.5 | mm | 0.31 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 50.07 | mm | 0.465 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The exponent of A8 of surface 16 is printed as "10^31 9". Used here: 10^-9, as in the other
  examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
- The text says that the stop moves with the second lens group (surfaces 7 to 16) and lies inside it
  or behind it; the place is only drawn.
