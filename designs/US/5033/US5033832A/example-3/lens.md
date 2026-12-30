# Zoom lens, 12 elements, 28.9 to 78.01 mm, f/4 to 8.2

- lens: US5033832A/example-3
- source: US5033832A
- example: Example 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 78.01
- f_number: 4 to 8.2
- half_field_deg: 37.2 to 15.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "High zoom-ratio lens system for covering
wide angle for compact camera". It has 12 elements and 1 aspheric surface. The focal length is 28.9
to 78.01 mm at f/4 to 8.2, with a half field of 37.2 to 15.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 16. No expected value depends on it. The text only says that the stop
  is behind the second lens group, so between surfaces 16 and 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 | d22 |
|---|---|---|---|---|---|---|
| 1 | 28.9 | 4 | 37.2 | 3.1 | 11.05 | 8.55 |
| 2 | 50.02 | 6.3 | 22.8 | 8.64 | 5.41 | 26.18 |
| 3 | 78.01 | 8.2 | 15.1 | 12.87 | 2.29 | 48.11 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -67 | 1.5 | 1.834 / 37.2 | element 1 |
| 2 | 30 | 1.72 | air |  |
| 3 | 32.292 | 5.83 | 1.6968 / 55.5 | element 2 |
| 4 | -46.739 | 0.1 | air |  |
| 5 | 91.788 | 2.6 | 1.6968 / 55.5 | element 3 |
| 6 | -126 | d6 | air |  |
| 7 | -23.649 | 1.2 | 1.83481 / 42.7 | element 4 |
| 8 | 10.441 | 4.02 | 1.80518 / 25.4 | element 5 |
| 9 | 537.627 | 0.95 | air |  |
| 10 | -28.796 | 1.5 | 1.76182 / 26.5 | element 6 |
| 11 | -35.614 | 1.54 | air |  |
| 12 | 15.559 | 6.21 | 1.48749 / 70.2 | element 7 |
| 13 | -10.828 | 1.35 | 1.80518 / 25.4 | element 8 |
| 14 | -43.306 | 0.56 | air |  |
| 15 | -500 | 2.3 | 1.73101 / 40.3 | element 9, asphere |
| 16 | -16.169 | d16 | air |  |
| 17 | -63.782 | 3.1 | 1.80518 / 25.4 | element 10 |
| 18 | -22.615 | 1.73 | air |  |
| 19 | -37.515 | 1.3 | 1.834 / 37.2 | element 11 |
| 20 | 612.885 | 3.73 | air |  |
| 21 | -12.921 | 1.4 | 1.7725 / 49.6 | element 12 |
| 22 | -113.145 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | -6.8111756E-05 | -5.7017969E-08 | 1.3544071E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.55 | mm | 0.4 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 50.02 | mm | 0.2 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26.18 | mm | 0.4 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 78.01 | mm | 0.312 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 48.11 | mm | 0.4 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
