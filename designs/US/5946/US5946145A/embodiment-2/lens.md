# Zoom lens, 11 elements, 38.8046 to 183.3269 mm, f/3.93 to 11

- lens: US5946145A/embodiment-2
- source: US5946145A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 38.8046 to 183.3269
- f_number: 3.93 to 11
- half_field_deg: 29.5 to 6.58
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 11
elements and 1 aspheric surface. The focal length is 38.8046 to 183.3269 mm at f/3.93 to 11, with a
half field of 29.5 to 6.58 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d9 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.8046 | 3.93 | 29.5 | 1.507 | 2.7339 | 4.801 | 21.1065 | 7.911 |
| 2 | 75.3471 | 6.26 | 15.48 | 13.1188 | 4.163 | 3.3719 | 12.0517 | 29.3939 |
| 3 | 125.5762 | 8.55 | 9.48 | 23.2186 | 5.4403 | 2.0946 | 7.1695 | 51.6425 |
| 4 | 183.3269 | 11 | 6.58 | 28.7528 | 6.2791 | 1.2558 | 3.893 | 76.1403 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.2784 | 4.27 | 1.48749 / 70.45 | element 1 |
| 2 | -36.5885 | 1.381 | 1.84666 / 23.83 | element 2 |
| 3 | -60.1436 | d3 | air |  |
| 4 | -32.9779 | 1 | 1.835 / 42.97 | element 3 |
| 5 | 28.5643 | 0.879 | air |  |
| 6 | 22.4693 | 3.767 | 1.76182 / 26.55 | element 4 |
| 7 | -40.8743 | d7 | air |  |
| 8 | -19.4738 | 1 | 1.835 / 42.97 | element 5 |
| 9 | 249.0346 | d9 | air |  |
| 10 | 165.9035 | 2.512 | 1.5145 / 63.05 | element 6 |
| 11 | -19.097 | 1.256 | air | asphere |
| 12 | infinity | 1.884 | air | stop |
| 13 | 33.9949 | 3.767 | 1.48749 / 70.45 | element 7 |
| 14 | -15.7174 | 1 | 1.84666 / 23.83 | element 8 |
| 15 | -25.9351 | d15 | air |  |
| 16 | 1628.8734 | 3.391 | 1.7552 / 27.53 | element 9 |
| 17 | -32.9521 | 0.242 | air |  |
| 18 | -194.3115 | 1.256 | 1.835 / 42.97 | element 10 |
| 19 | 84.9315 | 6.123 | air |  |
| 20 | -16.7244 | 1.507 | 1.8042 / 46.51 | element 11 |
| 21 | -325.1428 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 1.11017E-05 | -9.75638E-09 | 6.25157E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8046 | mm | 0.155 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.911 | mm | 0.2328276 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 75.3471 | mm | 0.301 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 29.3939 | mm | 0.4520826 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 125.5762 | mm | 0.502 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 51.6425 | mm | 0.7534572 | printed | Embodiment 2 in text.md |
| f_4 | focal length | position 4 | 183.3269 | mm | 0.733 | printed | Embodiment 2 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 76.1403 | mm | 1.0999614 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Half field: the patent prints "2 omega = 29.5 to 6.58", but these are half angles. The whole angle
  at 183 mm would give an image height of 10.5 mm. As half angles they give 20.9 to 22.0 mm at all
  positions, the half diagonal of 35 mm film, and the text names image heights up to 15 mm.
- The text prints the space behind surface 3 as "D33"; it is D3 of the table of spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
