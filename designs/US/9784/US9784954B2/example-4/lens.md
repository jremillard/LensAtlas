# Telephoto lens with a rear conversion lens, 19 elements, 408.738 mm, f/4.03

- lens: US9784954B2/example-4
- source: US9784954B2
- example: Embodiment 4 (Table 7), in text.md
- type: telephoto lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 408.738
- f_number: 4.03
- half_field_deg: 3.04
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens with a rear conversion lens by Samsung from the patent "Rear conversion lenses". It
has 19 elements with 1 aspheric surface. The focal length is 408.738 mm at f/4.03, with a half field
of 3.04 degrees. The first 28 surfaces are the telephoto lens, the next 9 the conversion lens, which
makes the image 1.4 times larger.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.04 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 207.797 | 10.73 | 1.48749 / 70.4 |  |
| 2 | -1331.507 | 0.3 | air |  |
| 3 | 98.708 | 21 | 1.43875 / 94.9 |  |
| 4 | -262.808 | 0.1 | air |  |
| 5 | -288.092 | 3.5 | 1.7859 / 43.9 |  |
| 6 | 5388.297 | 28.71 | air |  |
| 7 | 84.103 | 3 | 1.7433 / 49.2 |  |
| 8 | 46.358 | 0.207 | air |  |
| 9 | 46.36 | 15.89 | 1.43875 / 94.9 |  |
| 10 | 366.953 | 15.25 | air |  |
| 11 | 490.634 | 6 | 1.80518 / 25.5 |  |
| 12 | -106.559 | 2 | 1.883 / 40.8 |  |
| 13 | 81.365 | 41.75 | air |  |
| 14 | infinity | 4.5 | air | stop |
| 15 | -277.94 | 4.1 | 1.84666 / 23.8 |  |
| 16 | -56.241 | 1.8 | 1.60311 / 60.7 |  |
| 17 | 148.641 | 3.7 | air |  |
| 18 | -158.269 | 1.8 | 1.8061 / 33.3 |  |
| 19 | 123.928 | 3.4 | air |  |
| 20 | 209.019 | 6.73 | 1.8042 / 46.5 |  |
| 21 | -39.192 | 1.8 | 1.84666 / 23.8 |  |
| 22 | -116.747 | 12.75 | air |  |
| 23 | 253.967 | 5.26 | 1.881 / 40.1 |  |
| 24 | -89.594 | 1.11 | air |  |
| 25 | -84.359 | 1.5 | 1.51742 / 52.2 |  |
| 26 | 1457.94 | 20 | air |  |
| 27 | infinity | 1.5 | 1.5168 / 64.2 | plane plate |
| 28 | infinity | 33.051 | air |  |
| 29 | -110.8 | 3.106 | 2.1042 / 17.0 |  |
| 30 | -44.645 | 4.819 | air |  |
| 31 | -27.342 | 1.5 | 2.001 / 29.1 |  |
| 32 | 28.434 | 6.545 | 1.72825 / 28.3 |  |
| 33 | -339.284 | 0.1 | air |  |
| 34 | 185.368 | 9.374 | 1.51742 / 52.2 |  |
| 35 | -26.442 | 0.1 | air |  |
| 36 | -35.402 | 1.4 | 2.00178 / 19.3 | asphere |
| 37 | -46.669 | 20.288 | air |  |
| 38 | infinity | 2 | 1.5168 / 64.2 | plane plate |
| 39 | infinity | 1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 36 | -1 | 8.25968E-07 | 1.00264E-09 | -1.93563E-12 | 2.7993E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 408.738 | mm | 1.63 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
