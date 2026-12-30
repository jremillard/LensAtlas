# Zoom lens, 6 elements, 29 to 50 mm, f/4.5 to 7.8

- lens: US5162947A/example-5
- source: US5162947A
- example: Example 5 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 50
- f_number: 4.5 to 7.8
- half_field_deg: 36.4 to 23.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system for use with a compact
camera having a wide coverage of angles". It has 6 elements and 3 aspheric surfaces. The focal
length is 29 to 50 mm at f/4.5 to 7.8, with a half field of 36.4 to 23.9 degrees. The table gives 3
positions.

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
| 1 | 29 | 4.5 | 36.4 | 10.61 | 9.7 |
| 2 | 40 | 6.3 | 29 | 5.81 | 22.89 |
| 3 | 50 | 7.8 | 23.9 | 3.27 | 34.88 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -74.523 | 1.3 | 1.49186 / 57.4 | element 1 |
| 2 | 81.78 | 1.49 | air | asphere |
| 3 | -16.509 | 4.5 | 1.49186 / 57.4 | element 2 |
| 4 | -16.696 | 0.18 | air | asphere |
| 5 | 29.958 | 3.04 | 1.51633 / 64.1 | element 3 |
| 6 | -9.06 | 1.3 | 1.80518 / 25.4 | element 4 |
| 7 | -12.538 | d7 | air |  |
| 8 | -20.254 | 2.56 | 1.58547 / 29.9 | element 5, asphere |
| 9 | -13.083 | 4.06 | air |  |
| 10 | -9.993 | 1.4 | 1.744 / 44.8 | element 6 |
| 11 | -54.034 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 2.609953E-04 | -1.3475431E-06 | 1.581411E-07 |
| 4 | 0 | -5.1010293E-05 | 1.5071552E-06 | -5.2968803E-08 |
| 8 | 0 | 1.4960324E-05 | -3.2608025E-07 | 6.9066771E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Example 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.7 | mm | 0.13 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | Example 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 22.89 | mm | 0.13 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 50 | mm | 0.2 | printed | Example 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 34.88 | mm | 0.13 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms alpha_4, alpha_6 and alpha_8 are of 4th, 6th and 8th order; no conic constant
  is printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
