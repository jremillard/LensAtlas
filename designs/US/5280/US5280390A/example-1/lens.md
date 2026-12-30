# Zoom lens, 9 elements, 25.35 to 48.5 mm, f/4 to 7.4

- lens: US5280390A/example-1
- source: US5280390A
- example: Example 1, table 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 25.35 to 48.5
- f_number: 4 to 7.4
- half_field_deg: 39.8 to 24.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 25.35 to 48.5 mm at f/4 to 7.4, with a half field of 39.8 to
24.3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.0655 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d11 | d17 |
|---|---|---|---|---|---|
| 1 | 25.35 | 4 | 39.8 | 8.13 | 8.78 |
| 2 | 48.5 | 7.4 | 24.3 | 1.498 | 37.45 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.909 | 1.4 | 1.834 / 37.2 | element 1 |
| 2 | 11.074 | 4.359 | air |  |
| 3 | -47.87 | 1.6 | 1.73077 / 40.5 | element 2, asphere |
| 4 | -69.413 | 0.15 | air |  |
| 5 | 13.803 | 3.425 | 1.68893 / 31.1 | element 3 |
| 6 | 668.046 | 4.304 | air |  |
| 7 | 22.032 | 3.818 | 1.48749 / 70.2 | element 4 |
| 8 | -8.798 | 1.37 | 1.84666 / 23.8 | element 5 |
| 9 | -14.837 | 2.131 | air |  |
| 10 | -23.008 | 1.4 | 1.49176 / 57.4 | element 6 |
| 11 | -16.459 | d11 | air | asphere |
| 12 | -19.425 | 2.516 | 1.80518 / 25.4 | element 7 |
| 13 | -12.795 | 2.485 | air |  |
| 14 | -12.059 | 1.35 | 1.834 / 37.2 | element 8 |
| 15 | -19.788 | 1.966 | air |  |
| 16 | -12.026 | 1.4 | 1.834 / 37.2 | element 9 |
| 17 | -37.867 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -3.7032122E-05 | 8.346224E-08 | -3.9441858E-09 |
| 11 | 0 | 8.1550022E-05 | 2.2286662E-06 | -3.1993412E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.35 | mm | 0.101 | printed | Example 1, table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.78 | mm | 0.1521 | printed | Example 1, table 1 in text.md |
| f_2 | focal length | position 2 | 48.5 | mm | 0.194 | printed | Example 1, table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 37.45 | mm | 0.291 | printed | Example 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is between the cemented lens and the last lens of the front group. The
  place in this space is not printed.
- The coefficients are printed as "a_4, a_4, a_4" or with other wrong indices; they stand in the
  order of the powers 4, 6 and 8, as in the other examples.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.01 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
