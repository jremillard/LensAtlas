# Zoom lens, 6 elements, 28.9 to 50 mm, f/4.5 to 7.8

- lens: US5162947A/example-3
- source: US5162947A
- example: Example 3 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 50
- f_number: 4.5 to 7.8
- half_field_deg: 36.3 to 23.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system for use with a compact
camera having a wide coverage of angles". It has 6 elements and 1 aspheric surface. The focal length
is 28.9 to 50 mm at f/4.5 to 7.8, with a half field of 36.3 to 23.8 degrees. The table gives 3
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
| 1 | 28.9 | 4.5 | 36.3 | 11 | 9.54 |
| 2 | 40 | 6.3 | 28.8 | 5.9 | 23 |
| 3 | 50 | 7.8 | 23.8 | 3.26 | 35.09 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.61 | 1.4 | 1.49186 / 57.4 | element 1 |
| 2 | 32.148 | 1.53 | air | asphere |
| 3 | -15.741 | 6.5 | 1.6935 / 53.2 | element 2 |
| 4 | -25.191 | 0.2 | air |  |
| 5 | 30.247 | 3.08 | 1.56883 / 56.3 | element 3 |
| 6 | -8.589 | 1.3 | 1.80518 / 25.4 | element 4 |
| 7 | -13.414 | d7 | air |  |
| 8 | -23.303 | 2.36 | 1.80518 / 25.4 | element 5 |
| 9 | -15.67 | 4.15 | air |  |
| 10 | -11.281 | 1.4 | 1.7859 / 44.2 | element 6 |
| 11 | -92.13 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 1.3465738E-04 | -9.1656704E-07 | 9.3247586E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.54 | mm | 0.13 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 23 | mm | 0.13 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 50 | mm | 0.2 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 35.09 | mm | 0.13 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms alpha_4, alpha_6 and alpha_8 are of 4th, 6th and 8th order; no conic constant
  is printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
