# Zoom lens, 8 elements, 38.54 to 79.1 mm, f/3.3 to 6.8

- lens: US5000549A/example-2
- source: US5000549A
- example: Numerical Example 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.54 to 79.1
- f_number: 3.3 to 6.8
- half_field_deg: 29.3 to 15.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens for stabilizing the image". It has
8 elements and 2 aspheric surfaces. The focal length is 38.54 to 79.1 mm at f/3.3 to 6.8, with a
half field of 29.3 to 15.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d13 | d17 |
|---|---|---|---|---|---|
| 1 | 38.54 | 3.3 | 29.3 | 16.42 | 10.18769 |
| 2 | 51.82 | not given | not given | 10.37 | 24.18271 |
| 3 | 79.1 | 6.8 | 15.3 | 4.32 | 52.92086 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.64 | 4 | 1.5927 / 35.3 | element 1 |
| 2 | 19.12 | 2.68 | air |  |
| 3 | -20.96 | 0.8 | 1.83481 / 42.7 | element 2 |
| 4 | -111.37 | 1.08 | air |  |
| 5 | -39.53 | 3.68 | 1.78472 / 25.7 | element 3 |
| 6 | -20.81 | 4.89 | air |  |
| 7 | infinity | 0.96 | air | stop |
| 8 | 20.45 | 4 | 1.51633 / 64.1 | element 4 |
| 9 | -15.04 | 0 | air |  |
| 10 | -15.04 | 3 | 1.80518 / 25.4 | element 5 |
| 11 | 191.97 | 0.77 | air |  |
| 12 | 118.94 | 3.88 | 1.68893 / 31.1 | element 6 |
| 13 | -22.98 | d13 | air | asphere |
| 14 | -61.46 | 4 | 1.80518 / 25.4 | element 7 |
| 15 | -18.71 | 2.33 | air |  |
| 16 | -12.74 | 1.5 | 1.834 / 37.2 | element 8, asphere |
| 17 | 904.57 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 13 | 0 | 1.991E-05 | 1.037E-05 | 2.569E-07 | 3.371E-08 | 4.131E-09 | -1.085E-09 | 2.448E-11 | 2.265E-12 |
| 16 | 0 | 3.935E-05 | 2.436E-05 | 7.147E-07 | 1.609E-08 | 1.15E-08 | -6.246E-10 | 4.543E-11 | 8.692E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.54 | mm | 0.154 | printed | Numerical Example 2 in text.md |
| f_2 | focal length | position 2 | 51.82 | mm | 0.207 | printed | Numerical Example 2 in text.md |
| f_3 | focal length | position 3 | 79.1 | mm | 0.316 | printed | Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- B to E are the terms of 4th to 10th order of the aspheres, A' to D' those of 3rd to 9th order:
  with this reading the axis rays of the full aperture focus within 0.4 mm at all positions.
- Part of the first lens group moves sideways to hold the picture still. The table shows it centred.
- The heading prints F = 38.53 for the short end, the table of spaces 38.54.
- The text prints "F 1" and "F 2" for the first two radii instead of R 1 and R 2.
- The table was read by an AI from the text of the patent and traced before it was taken.
