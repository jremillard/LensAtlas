# Zoom lens, 12 elements, 28.9 to 77.37 mm, f/4 to 8.9

- lens: US5218476A/example-2
- source: US5218476A
- example: Example 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 77.37
- f_number: 4 to 8.9
- half_field_deg: 36.4 to 15.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 12 elements and 2
aspheric surfaces. The focal length is 28.9 to 77.37 mm at f/4 to 8.9, with a half field of 36.4 to
15.4 degrees. The table gives 3 positions.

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
| 1 | 28.9 | 4 | 36.4 | 3.1 | 8.77 | 8.13 |
| 2 | 50.04 | 6.5 | 23 | 6.4 | 4.29 | 26.42 |
| 3 | 77.37 | 8.9 | 15.4 | 10.27 | 2.05 | 48.75 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -67 | 1.5 | 1.834 / 37.2 | element 1 |
| 2 | 44.499 | 0.28 | air |  |
| 3 | 53.147 | 4.86 | 1.6968 / 55.5 | element 2 |
| 4 | -35.949 | 0.1 | air |  |
| 5 | 56.496 | 1.79 | 1.6968 / 55.5 | element 3 |
| 6 | 102.554 | d6 | air |  |
| 7 | -18.376 | 1.2 | 1.83481 / 42.7 | element 4 |
| 8 | 15.85 | 3.18 | 1.80518 / 25.4 | element 5 |
| 9 | -146.081 | 0.59 | air |  |
| 10 | -88.965 | 1.4 | 1.49176 / 57.4 | element 6, asphere |
| 11 | -47.903 | 0.48 | air |  |
| 12 | 17.796 | 6.7 | 1.48749 / 70.2 | element 7 |
| 13 | -10.202 | 1.5 | 1.80518 / 25.4 | element 8 |
| 14 | -26.102 | 0.49 | air |  |
| 15 | -1836.662 | 2.2 | 1.73077 / 40.5 | element 9 |
| 16 | -17.51 | d16 | air | asphere |
| 17 | -39.25 | 2.37 | 1.80518 / 25.4 | element 10 |
| 18 | -18.754 | 1.53 | air |  |
| 19 | -34.599 | 1.3 | 1.834 / 37.2 | element 11 |
| 20 | 105.749 | 4.2 | air |  |
| 21 | -10.382 | 1.4 | 1.7725 / 49.6 | element 12 |
| 22 | -33.09 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -3.0610322E-05 | 1.730828E-08 | 1.781947E-09 |
| 16 | 0 | 4.0322927E-05 | 1.458405E-07 | 7.6957961E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.13 | mm | 0.1734 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 50.04 | mm | 0.2 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26.42 | mm | 0.30024 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 77.37 | mm | 0.309 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 48.75 | mm | 0.46422 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The A6 of surface 10 is printed as 17308280 x 10^-7, without "0." in front. The other examples
  have 0.17308280 x 10^-7.
- The table was read by an AI from the text of the patent and traced before it was taken.
- The text says that the stop moves with the second lens group (surfaces 7 to 16) and lies inside it
  or behind it; the place is only drawn.
