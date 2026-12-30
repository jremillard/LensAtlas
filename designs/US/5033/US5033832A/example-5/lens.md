# Zoom lens, 11 elements, 28.93 to 78.01 mm, f/4 to 8.2

- lens: US5033832A/example-5
- source: US5033832A
- example: Example 5 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.93 to 78.01
- f_number: 4 to 8.2
- half_field_deg: 37.1 to 15.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "High zoom-ratio lens system for covering
wide angle for compact camera". It has 11 elements and 1 aspheric surface. The focal length is 28.93
to 78.01 mm at f/4 to 8.2, with a half field of 37.1 to 15.1 degrees. The table gives 3 positions.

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
| 1 | 28.93 | 4 | 37.1 | 3.1 | 10.93 | 8.65 |
| 2 | 50.01 | 6.3 | 22.8 | 10.56 | 5.47 | 26.34 |
| 3 | 78.01 | 8.2 | 15.1 | 17.74 | 2.47 | 47.46 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -67 | 1.5 | 1.834 / 37.2 | element 1 |
| 2 | 30.838 | 3.07 | air |  |
| 3 | 36.307 | 5.55 | 1.6968 / 55.5 | element 2 |
| 4 | -42.624 | 0.1 | air |  |
| 5 | 113.155 | 2.17 | 1.6968 / 55.5 | element 3 |
| 6 | -350.252 | d6 | air |  |
| 7 | -20.717 | 1.2 | 1.83481 / 42.7 | element 4 |
| 8 | 14.347 | 3.53 | 1.80518 / 25.4 | element 5 |
| 9 | -150.908 | 2.22 | air |  |
| 10 | 16.212 | 6.7 | 1.48749 / 70.2 | element 6 |
| 11 | -11.34 | 1.35 | 1.80518 / 25.4 | element 7 |
| 12 | -44.813 | 0.39 | air |  |
| 13 | -333.341 | 2.3 | 1.73077 / 40.5 | element 8, asphere |
| 14 | -16.566 | d14 | air |  |
| 15 | -69.168 | 3.4 | 1.80518 / 25.4 | element 9 |
| 16 | -22.389 | 1.9 | air |  |
| 17 | -29.098 | 1.3 | 1.834 / 37.2 | element 10 |
| 18 | -428.437 | 3.53 | air |  |
| 19 | -13.204 | 1.4 | 1.79952 / 42.2 | element 11 |
| 20 | -90.458 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -6.1321151E-05 | -8.0587532E-08 | 1.1442522E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.93 | mm | 0.4 | printed | Example 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.65 | mm | 0.4 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 50.01 | mm | 0.4 | printed | Example 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26.34 | mm | 0.4 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 78.01 | mm | 0.4 | printed | Example 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 47.46 | mm | 0.4 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
