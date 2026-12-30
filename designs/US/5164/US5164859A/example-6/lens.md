# Zoom lens, 9 elements, 28.92 to 68 mm, f/3.5 to 8.2

- lens: US5164859A/example-6
- source: US5164859A
- example: Example 6 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.92 to 68
- f_number: 3.5 to 8.2
- half_field_deg: 37.7 to 17.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system for use with a compact
camera having a wide coverage of angles". It has 9 elements and 2 aspheric surfaces. The focal
length is 28.92 to 68 mm at f/3.5 to 8.2, with a half field of 37.7 to 17.9 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.015 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d11 | d17 |
|---|---|---|---|---|---|
| 1 | 28.92 | 3.5 | 37.7 | 9.04 | 8.51 |
| 2 | 50 | 6 | 23.9 | 3.5 | 29.9 |
| 3 | 68 | 8.2 | 17.9 | 1.49 | 48.17 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1000 | 1.2 | 1.73077 / 40.5 | element 1 |
| 2 | 25.825 | 4.11 | air | asphere |
| 3 | -14.363 | 1.1 | 1.83481 / 42.7 | element 2 |
| 4 | -27.711 | 0.2 | air |  |
| 5 | 34.987 | 6.7 | 1.72047 / 34.7 | element 3 |
| 6 | -30.577 | 1.16 | air |  |
| 7 | 23.491 | 4.02 | 1.48749 / 70.2 | element 4 |
| 8 | -11.372 | 1.3 | 1.80518 / 25.4 | element 5 |
| 9 | -20.576 | 2.03 | air |  |
| 10 | -41.988 | 1.35 | 1.49176 / 57.4 | element 6, asphere |
| 11 | -21.682 | d11 | air |  |
| 12 | -31.728 | 2.69 | 1.80518 / 25.4 | element 7 |
| 13 | -15.809 | 1.47 | air |  |
| 14 | -19.145 | 1.35 | 1.834 / 37.2 | element 8 |
| 15 | -49.397 | 3.48 | air |  |
| 16 | -11.168 | 1.4 | 1.79952 / 42.2 | element 9 |
| 17 | -42.43 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 4.3771496E-05 | 3.3409765E-09 | 6.151735E-09 |
| 10 | 0 | -3.6242524E-05 | -2.8552038E-07 | 3.8808464E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.92 | mm | 0.116 | printed | Example 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.51 | mm | 0.13 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 29.9 | mm | 0.13 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Example 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 48.17 | mm | 0.13 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the diaphragm between the front part 1F (surfaces 1 to 9) and the plastic lens
  1R (surfaces 10 and 11) of the first group. Its distance is not printed; the middle of the space
  is used.
- The aspheric terms alpha_4, alpha_6 and alpha_8 are of 4th, 6th and 8th order; no conic constant
  is printed.
- d of surface 2 is printed as 4.21. With 4.11 the three printed focal lengths and the three printed
  image distances come out within 0.03 mm (0.5 to 0.8 % off with 4.21). 4.11 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
