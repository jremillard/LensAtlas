# Zoom lens, 12 elements, 28.92 to 77.93 mm, f/3.6 to 8.3

- lens: US5218476A/example-1
- source: US5218476A
- example: Example 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.92 to 77.93
- f_number: 3.6 to 8.3
- half_field_deg: 36.5 to 15.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 12 elements and 1
aspheric surface. The focal length is 28.92 to 77.93 mm at f/3.6 to 8.3, with a half field of 36.5
to 15.2 degrees. The table gives 3 positions.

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
| 1 | 28.92 | 3.6 | 36.5 | 3 | 10.72 | 8.51 |
| 2 | 50 | 5.9 | 23 | 6.08 | 5.2 | 27.08 |
| 3 | 77.93 | 8.3 | 15.2 | 11.46 | 2.27 | 48.23 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -67 | 1.5 | 1.834 / 37.2 | element 1 |
| 2 | 33.539 | 0.19 | air |  |
| 3 | 36.02 | 6.24 | 1.6968 / 55.5 | element 2 |
| 4 | -36.02 | 0.1 | air |  |
| 5 | 55.774 | 2.16 | 1.6968 / 55.5 | element 3 |
| 6 | 224.435 | d6 | air |  |
| 7 | -19.015 | 1.2 | 1.83481 / 42.7 | element 4 |
| 8 | 11.851 | 4.07 | 1.80518 / 25.4 | element 5 |
| 9 | -378.015 | 0.61 | air |  |
| 10 | -35.419 | 1.5 | 1.53172 / 48.9 | element 6 |
| 11 | -29.073 | 1.94 | air |  |
| 12 | 19.004 | 6.7 | 1.48749 / 70.2 | element 7 |
| 13 | -11.083 | 1.5 | 1.80518 / 25.4 | element 8 |
| 14 | -27.707 | 0.26 | air |  |
| 15 | 167.763 | 2.4 | 1.58913 / 61.2 | element 9 |
| 16 | -18.09 | d16 | air | asphere |
| 17 | -131.592 | 3 | 1.80518 / 25.4 | element 10 |
| 18 | -19.663 | 0.85 | air |  |
| 19 | -26.777 | 1.3 | 1.834 / 37.2 | element 11 |
| 20 | 1103.452 | 3.63 | air |  |
| 21 | -11.955 | 1.4 | 1.7725 / 49.6 | element 12 |
| 22 | -125.637 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | 4.6086379E-05 | 8.2005465E-09 | 1.018667E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.92 | mm | 0.116 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.51 | mm | 0.17352 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 27.08 | mm | 0.3 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 77.93 | mm | 0.312 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 48.23 | mm | 0.46758 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The text says that the stop moves with the second lens group (surfaces 7 to 16) and lies inside it
  or behind it; the place is only drawn.
