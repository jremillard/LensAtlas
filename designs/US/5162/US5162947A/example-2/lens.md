# Zoom lens, 6 elements, 28.8 to 50 mm, f/4.5 to 7.8

- lens: US5162947A/example-2
- source: US5162947A
- example: Example 2 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 50
- f_number: 4.5 to 7.8
- half_field_deg: 36.7 to 23.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system for use with a compact
camera having a wide coverage of angles". It has 6 elements and 3 aspheric surfaces. The focal
length is 28.8 to 50 mm at f/4.5 to 7.8, with a half field of 36.7 to 23.9 degrees. The table gives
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
| 1 | 28.8 | 4.5 | 36.7 | 9.7 | 9.96 |
| 2 | 40 | 6.3 | 28.9 | 5.49 | 22.51 |
| 3 | 50 | 7.8 | 23.9 | 3.31 | 33.78 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.851 | 1.25 | 1.51633 / 64.1 | element 1 |
| 2 | 28.043 | 2.45 | air |  |
| 3 | -21.667 | 4.35 | 1.49186 / 57.4 | element 2, asphere |
| 4 | -23.688 | 3.77 | air | asphere |
| 5 | 31.551 | 3.25 | 1.49831 / 65 | element 3 |
| 6 | -8 | 1.3 | 1.80518 / 25.4 | element 4 |
| 7 | -10.707 | d7 | air |  |
| 8 | -19 | 2.19 | 1.58547 / 29.9 | element 5, asphere |
| 9 | -13.771 | 5.28 | air |  |
| 10 | -9.974 | 1.4 | 1.717 / 47.9 | element 6 |
| 11 | -65.191 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.6196547E-04 | 3.3966042E-06 | -1.7979629E-08 |
| 4 | 0 | 5.5028021E-05 | 4.2858951E-06 | -9.413347E-09 |
| 8 | 0 | 1.619338E-05 | -3.1705545E-07 | 6.5675921E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.96 | mm | 0.2 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 22.51 | mm | 0.2 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 50 | mm | 0.2 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 33.78 | mm | 0.2 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms alpha_4, alpha_6 and alpha_8 are of 4th, 6th and 8th order; no conic constant
  is printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
