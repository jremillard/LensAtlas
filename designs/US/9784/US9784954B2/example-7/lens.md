# Telephoto lens with a rear conversion lens, 19 elements, 408.738 mm, f/4.03

- lens: US9784954B2/example-7
- source: US9784954B2
- example: Embodiment 7 (Table 13), in text.md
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
| 28 | infinity | 33.076 | air |  |
| 29 | -111.47 | 2.963 | 2.1042 / 17.0 |  |
| 30 | -47.592 | 4.596 | air |  |
| 31 | -32.277 | 1.5 | 2.001 / 29.1 |  |
| 32 | 25.39 | 6.503 | 1.76182 / 26.5 |  |
| 33 | 1314.241 | 0.1 | air |  |
| 34 | 81.168 | 8.349 | 1.48749 / 70.4 |  |
| 35 | -34.193 | 0.1 | air |  |
| 36 | -64.039 | 1.4 | 1.88202 / 37.2 |  |
| 37 | -116.896 | 20.243 | air | asphere |
| 38 | infinity | 2 | 1.5168 / 64.2 | plane plate |
| 39 | infinity | 1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 37 | -1 | -3.52898E-06 | -5.90816E-10 | -1.00491E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 408.738 | mm | 1.63 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
