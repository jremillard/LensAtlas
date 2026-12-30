# Zoom lens, 6 elements, 39 to 60 mm, f/4.5 to 6.9

- lens: US5309285A/example-3
- source: US5309285A
- example: Example 3 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 60
- f_number: 4.5 to 6.9
- half_field_deg: 28.6 to 19.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system for use with a
compact camera". It has 6 elements and 2 aspheric surfaces. The focal length is 39 to 60 mm at f/4.5
to 6.9, with a half field of 28.6 to 19.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 39 | 4.5 | 28.6 | 9.37 | 13.34 |
| 2 | 50 | 5.8 | 23.3 | 5.468 | 24.8 |
| 3 | 60 | 6.9 | 19.9 | 3.163 | 35.21 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.986 | 1.5 | 1.49186 / 57.4 | element 1 |
| 2 | 29.028 | 2.063 | air | asphere |
| 3 | -29.571 | 1.217 | 1.58547 / 29.9 | element 2 |
| 4 | -56.743 | 6.448 | air |  |
| 5 | 57.586 | 3.49 | 1.70154 / 41.2 | element 3 |
| 6 | -9.315 | 1.3 | 1.80518 / 25.4 | element 4 |
| 7 | -19.599 | d7 | air |  |
| 8 | -21.66 | 1.9 | 1.58547 / 29.9 | element 5, asphere |
| 9 | -15.477 | 4.882 | air |  |
| 10 | -10.798 | 1.4 | 1.713 / 53.8 | element 6 |
| 11 | -48.284 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 4.7598226E-05 | -7.9170457E-08 | 8.0726584E-09 |
| 8 | 0 | 2.8932129E-05 | 8.1877936E-08 | 3.1988019E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 13.34 | mm | 0.234 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 24.8 | mm | 0.3 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 35.21 | mm | 0.36 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The list of aspheric coefficients calls the first aspheric surface the fourth one. The table marks
  surface 2, and with the coefficients at surface 2 the rays come together four times better, so
  surface 2 is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
