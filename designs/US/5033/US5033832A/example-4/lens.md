# Zoom lens, 11 elements, 28.9 to 78.01 mm, f/4 to 8.2

- lens: US5033832A/example-4
- source: US5033832A
- example: Example 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 78.01
- f_number: 4 to 8.2
- half_field_deg: 37.4 to 15.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "High zoom-ratio lens system for covering
wide angle for compact camera". It has 11 elements and 1 aspheric surface. The focal length is 28.9
to 78.01 mm at f/4 to 8.2, with a half field of 37.4 to 15.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 14. No expected value depends on it. The text only says that the stop
  is behind the second lens group, so between surfaces 14 and 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 28.9 | 4 | 37.4 | 3.5 | 11.05 | 8.64 |
| 2 | 50 | 6.3 | 23 | 9.96 | 5.52 | 26.78 |
| 3 | 78.01 | 8.2 | 15.1 | 17.42 | 2.46 | 47.62 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -67 | 1.5 | 1.834 / 37.2 | element 1 |
| 2 | 31.7 | 3.52 | air |  |
| 3 | 36.881 | 5.83 | 1.58913 / 61.2 | element 2 |
| 4 | -37.372 | 0.1 | air |  |
| 5 | 83.934 | 2.43 | 1.6968 / 55.5 | element 3 |
| 6 | -231.881 | d6 | air |  |
| 7 | -23.862 | 1.2 | 1.83481 / 42.7 | element 4 |
| 8 | 11.718 | 3.98 | 1.80518 / 25.4 | element 5 |
| 9 | -353.01 | 3.48 | air |  |
| 10 | 16.764 | 6.7 | 1.48749 / 70.2 | element 6 |
| 11 | -10.853 | 1.35 | 1.80518 / 25.4 | element 7 |
| 12 | -49.651 | 0.6 | air |  |
| 13 | -249.998 | 2.3 | 1.73101 / 40.3 | element 8, asphere |
| 14 | -16.13 | d14 | air |  |
| 15 | -40.827 | 2.92 | 1.80518 / 25.4 | element 9 |
| 16 | -21.563 | 2.94 | air |  |
| 17 | -29.948 | 1.3 | 1.834 / 37.2 | element 10 |
| 18 | -133.219 | 3.53 | air |  |
| 19 | -13.106 | 1.4 | 1.7725 / 49.6 | element 11 |
| 20 | -80.809 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -5.4149571E-05 | -4.4937568E-08 | 1.1545667E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Example 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.64 | mm | 0.4 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26.78 | mm | 0.4 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 78.01 | mm | 0.312 | printed | Example 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 47.62 | mm | 0.4 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
