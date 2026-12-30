# Zoom lens, 7 elements, 28.9 to 55 mm, f/3.6 to 6.8

- lens: US5162947A/example-6
- source: US5162947A
- example: Example 6 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 55
- f_number: 3.6 to 6.8
- half_field_deg: 36.4 to 21.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system for use with a compact
camera having a wide coverage of angles". It has 7 elements and 1 aspheric surface. The focal length
is 28.9 to 55 mm at f/3.6 to 6.8, with a half field of 36.4 to 21.7 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d7 | d13 |
|---|---|---|---|---|---|
| 1 | 28.9 | 3.6 | 36.4 | 10.15 | 8.38 |
| 2 | 40 | 5 | 28.6 | 6.14 | 20.22 |
| 3 | 55 | 6.8 | 21.7 | 3.29 | 36.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -82.758 | 1.5 | 1.73101 / 40.3 | element 1 |
| 2 | 79.204 | 1.13 | air | asphere |
| 3 | -17.282 | 3.28 | 1.8061 / 40.9 | element 2 |
| 4 | -17.854 | 0.12 | air |  |
| 5 | 35.828 | 5.18 | 1.51633 / 64.1 | element 3 |
| 6 | -7.863 | 1.49 | 1.80518 / 25.4 | element 4 |
| 7 | -10.49 | d7 | air |  |
| 8 | -28.665 | 2.64 | 1.80518 / 25.4 | element 5 |
| 9 | -15.537 | 3.03 | air |  |
| 10 | -12.41 | 1.5 | 1.834 / 37.2 | element 6 |
| 11 | -29.126 | 1.66 | air |  |
| 12 | -16.209 | 1.5 | 1.834 / 37.2 | element 7 |
| 13 | -59.144 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 1.9804673E-04 | 1.1076836E-06 | 7.51266E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Example 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.38 | mm | 0.13 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | Example 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 20.22 | mm | 0.13 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 55 | mm | 0.22 | printed | Example 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 36.2 | mm | 0.13 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms alpha_4, alpha_6 and alpha_8 are of 4th, 6th and 8th order; no conic constant
  is printed.
- The longest focal length is printed as 50.0. The table of spaces gives 55.06, the printed image
  distance 36.20 and the printed half field of 21.7 degrees belong to 55 mm, so 55.0 is meant and
  used.
- The table was read by an AI from the text of the patent and traced before it was taken.
