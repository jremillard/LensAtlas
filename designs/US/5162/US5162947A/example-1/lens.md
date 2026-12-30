# Zoom lens, 6 elements, 28.8 to 50 mm, f/4.5 to 7.8

- lens: US5162947A/example-1
- source: US5162947A
- example: Example 1 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 50
- f_number: 4.5 to 7.8
- half_field_deg: 36.5 to 23.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system for use with a compact
camera having a wide coverage of angles". It has 6 elements and 3 aspheric surfaces. The focal
length is 28.8 to 50 mm at f/4.5 to 7.8, with a half field of 36.5 to 23.8 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 28.8 | 4.5 | 36.5 | 9.6 | 9.52 |
| 2 | 40 | 6.3 | 28.9 | 5.44 | 21.82 |
| 3 | 50 | 7.8 | 23.8 | 3.3 | 32.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1155.862 | 2 | 1.50137 / 56.4 | element 1 |
| 2 | 44.414 | 1.83 | air |  |
| 3 | -20.974 | 4.16 | 1.49186 / 57.4 | element 2, asphere |
| 4 | -24.155 | 3.83 | air | asphere |
| 5 | 28.793 | 3.18 | 1.49831 / 65 | element 3 |
| 6 | -8.263 | 1.3 | 1.80518 / 25.4 | element 4 |
| 7 | -11.036 | d7 | air |  |
| 8 | -19.003 | 2.24 | 1.58547 / 29.9 | element 5, asphere |
| 9 | -13.79 | 5.22 | air |  |
| 10 | -9.774 | 1.4 | 1.717 / 47.9 | element 6 |
| 11 | -62.017 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.3199124E-04 | 3.3020762E-06 | -2.0227944E-08 |
| 4 | 0 | 6.6251988E-05 | 4.351987E-06 | -1.9786341E-08 |
| 8 | 0 | 1.9537588E-05 | -2.7364726E-07 | 6.8890548E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.52 | mm | 0.13 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 21.82 | mm | 0.13 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 50 | mm | 0.2 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 32.8 | mm | 0.13 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms alpha_4, alpha_6 and alpha_8 are of 4th, 6th and 8th order; no conic constant
  is printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
