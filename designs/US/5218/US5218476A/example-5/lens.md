# Zoom lens, 12 elements, 28.9 to 78.07 mm, f/4 to 8.2

- lens: US5218476A/example-5
- source: US5218476A
- example: Example 5 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 78.07
- f_number: 4 to 8.2
- half_field_deg: 36.7 to 15.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 12 elements and 2
aspheric surfaces. The focal length is 28.9 to 78.07 mm at f/4 to 8.2, with a half field of 36.7 to
15.3 degrees. The table gives 3 positions.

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
| 1 | 28.9 | 4 | 36.7 | 3.1 | 9.9 | 8.51 |
| 2 | 50.09 | 6.1 | 22.9 | 7.58 | 4.9 | 26.02 |
| 3 | 78.07 | 8.2 | 15.3 | 11.52 | 2.27 | 47.86 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -67 | 1.5 | 1.834 / 37.2 | element 1 |
| 2 | 30.001 | 0.68 | air |  |
| 3 | 30.169 | 5.94 | 1.6968 / 55.5 | element 2 |
| 4 | -43.983 | 0.1 | air |  |
| 5 | 77.305 | 2.27 | 1.6968 / 55.5 | element 3 |
| 6 | -931.231 | d6 | air |  |
| 7 | -22.586 | 1.2 | 1.83481 / 42.7 | element 4 |
| 8 | 10.127 | 4.08 | 1.80518 / 25.4 | element 5 |
| 9 | 231.014 | 1.87 | air |  |
| 10 | -34.701 | 1.4 | 1.49176 / 57.4 | element 6, asphere |
| 11 | -28.642 | 0.58 | air |  |
| 12 | 16.699 | 6.7 | 1.48749 / 70.2 | element 7 |
| 13 | -10.395 | 1.8 | 1.80518 / 25.4 | element 8 |
| 14 | -26.607 | 0.09 | air |  |
| 15 | 1036.687 | 2.4 | 1.58913 / 61.2 | element 9 |
| 16 | -16.961 | d16 | air | asphere |
| 17 | 207.307 | 3.1 | 1.80518 / 25.4 | element 10 |
| 18 | -22.394 | 0.48 | air |  |
| 19 | -38.014 | 1.3 | 1.834 / 37.2 | element 11 |
| 20 | 44.888 | 4.5 | air |  |
| 21 | -10.31 | 1.4 | 1.7725 / 49.6 | element 12 |
| 22 | -49.443 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -3.0610322E-05 | 1.730828E-08 | 1.781947E-09 |
| 16 | 0 | 4.0322927E-05 | 1.458405E-07 | 7.6957961E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Example 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.51 | mm | 0.1734 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 50.09 | mm | 0.2 | printed | Example 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26.02 | mm | 0.30054 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 78.07 | mm | 0.312 | printed | Example 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 47.86 | mm | 0.46842 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The text says that the stop moves with the second lens group (surfaces 7 to 16) and lies inside it
  or behind it; the place is only drawn.
