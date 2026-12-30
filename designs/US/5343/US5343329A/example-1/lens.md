# Zoom lens, 8 elements, 29 to 77.39 mm, f/3.6 to 8.5

- lens: US5343329A/example-1
- source: US5343329A
- example: Example 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 77.39
- f_number: 3.6 to 8.5
- half_field_deg: 36.6 to 15.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements and 3 aspheric surfaces. The focal length is 29 to 77.39 mm at f/3.6 to 8.5, with a half
field of 36.6 to 15.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 29 | 3.6 | 36.6 | 3.9 | 11.44 | 8.1 |
| 2 | 50 | 6 | 23 | 7.27 | 5.53 | 27.6 |
| 3 | 77.39 | 8.5 | 15.4 | 10.48 | 2.47 | 51.79 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.988 | 1.5 | 1.834 / 37.2 | element 1 |
| 2 | 90.498 | 2.88 | air |  |
| 3 | 52.111 | 4 | 1.6968 / 55.5 | element 2 |
| 4 | -29.362 | d4 | air | asphere |
| 5 | -16.814 | 1.5 | 1.73077 / 40.5 | element 3 |
| 6 | 27.555 | 2.67 | 1.80518 / 25.4 | element 4 |
| 7 | -74.154 | 3.56 | air |  |
| 8 | 15.613 | 2.3 | 1.80518 / 25.4 | element 5 |
| 9 | 9.481 | 6.44 | 1.58913 / 61.2 | element 6 |
| 10 | -20.364 | d10 | air | asphere |
| 11 | -25.577 | 3.4 | 1.68893 / 31.1 | element 7, asphere |
| 12 | -15.02 | 2.7 | air |  |
| 13 | -10.02 | 1.4 | 1.7725 / 49.6 | element 8 |
| 14 | -125.86 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 7.1014234E-06 | 1.8285133E-09 | -7.7801825E-12 |
| 10 | 0 | 5.5216448E-05 | 3.6450519E-07 | -9.2039024E-10 |
| 11 | 0 | 5.022295E-05 | 2.0250687E-07 | 5.3626768E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.1 | mm | 0.174 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 27.6 | mm | 0.3 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 77.39 | mm | 0.31 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 51.79 | mm | 0.46434 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
