# Zoom lens, 9 elements, 28.9 to 68 mm, f/3.5 to 8.2

- lens: US5164859A/example-2
- source: US5164859A
- example: Example 2 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28.9 to 68
- f_number: 3.5 to 8.2
- half_field_deg: 37.9 to 17.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system for use with a compact
camera having a wide coverage of angles". It has 9 elements and 2 aspheric surfaces. The focal
length is 28.9 to 68 mm at f/3.5 to 8.2, with a half field of 37.9 to 17.9 degrees. The table gives
2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d11 | d17 |
|---|---|---|---|---|---|
| 1 | 28.9 | 3.5 | 37.9 | 11.52 | 8.55 |
| 2 | 68 | 8.2 | 17.9 | 3.26 | 50.57 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -319.19 | 1.2 | 1.73077 / 40.5 | element 1 |
| 2 | 26.067 | 2.1 | air | asphere |
| 3 | -26.975 | 1.2 | 1.83481 / 42.7 | element 2 |
| 4 | -185.357 | 0.5 | air |  |
| 5 | 60.532 | 6.7 | 1.69895 / 30.1 | element 3 |
| 6 | -58.445 | 1.19 | air |  |
| 7 | 14.343 | 6.69 | 1.48749 / 70.2 | element 4 |
| 8 | -11.421 | 1.2 | 1.80518 / 25.4 | element 5 |
| 9 | -16.327 | 0.1 | air |  |
| 10 | -102.627 | 1.5 | 1.49186 / 57.4 | element 6 |
| 11 | -48.561 | d11 | air | asphere |
| 12 | -31.576 | 2.95 | 1.80518 / 25.4 | element 7 |
| 13 | -15.331 | 2.16 | air |  |
| 14 | -13.511 | 1.35 | 1.834 / 37.2 | element 8 |
| 15 | -32.718 | 2.41 | air |  |
| 16 | -14.205 | 1.4 | 1.834 / 37.2 | element 9 |
| 17 | -49.509 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 5.929002E-05 | 2.2079505E-07 | 1.1889496E-08 |
| 11 | 0 | 8.871941E-05 | 3.7454732E-07 | 5.1216085E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.55 | mm | 0.2 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 50.57 | mm | 0.2 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the diaphragm stands behind the first lens group (surfaces 1 to 11). Its
  distance is not printed.
- The aspheric terms alpha_4, alpha_6 and alpha_8 are of 4th, 6th and 8th order; no conic constant
  is printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
