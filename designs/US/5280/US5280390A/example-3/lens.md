# Zoom lens, 9 elements, 25.9 to 48.7 mm, f/3.9 to 7.3

- lens: US5280390A/example-3
- source: US5280390A
- example: Example 3, table 3 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 25.9 to 48.7
- f_number: 3.9 to 7.3
- half_field_deg: 39.3 to 24.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 25.9 to 48.7 mm at f/3.9 to 7.3, with a half field of 39.3 to
24.3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.136 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d11 | d17 |
|---|---|---|---|---|---|
| 1 | 25.9 | 3.9 | 39.3 | 8.349 | 8.5 |
| 2 | 48.7 | 7.3 | 24.3 | 1.552 | 36.37 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -525.996 | 1.5 | 1.73077 / 40.5 | element 1 |
| 2 | 10.96 | 4.005 | air | asphere |
| 3 | -60.102 | 1.5 | 1.834 / 37.2 | element 2 |
| 4 | -71.037 | 0.15 | air |  |
| 5 | 15.703 | 3.41 | 1.72047 / 34.7 | element 3 |
| 6 | -484.431 | 5.299 | air |  |
| 7 | 20.33 | 3.619 | 1.48749 / 70.2 | element 4 |
| 8 | -10.67 | 1.4 | 1.84666 / 23.8 | element 5 |
| 9 | -17.722 | 2.272 | air |  |
| 10 | -17.208 | 1.35 | 1.49176 / 57.4 | element 6 |
| 11 | -13.36 | d11 | air | asphere |
| 12 | -18.544 | 2.286 | 1.80518 / 25.4 | element 7 |
| 13 | -13.991 | 2.434 | air |  |
| 14 | -18.837 | 1.35 | 1.8061 / 40.9 | element 8 |
| 15 | -28.759 | 3.161 | air |  |
| 16 | -11 | 1.4 | 1.834 / 37.2 | element 9 |
| 17 | -32.119 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 5.4118651E-06 | 3.1939602E-07 | -3.4980168E-09 |
| 11 | 0 | 1.1905908E-04 | 2.3921033E-07 | 4.6485914E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.9 | mm | 0.104 | printed | Example 3, table 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.5 | mm | 0.1554 | printed | Example 3, table 3 in text.md |
| f_2 | focal length | position 2 | 48.7 | mm | 0.195 | printed | Example 3, table 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 36.37 | mm | 0.2922 | printed | Example 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is between the cemented lens and the last lens of the front group. The
  place in this space is not printed.
- The coefficients are printed as "a_4, a_4, a_4" or with other wrong indices; they stand in the
  order of the powers 4, 6 and 8, as in the other examples.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0062 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
