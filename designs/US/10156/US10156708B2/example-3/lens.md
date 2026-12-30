# Projection zoom lens, 9 elements, 16.9 to 20.28 mm, f/1.6 to 1.74

- lens: US10156708B2/example-3
- source: US10156708B2
- example: Example 3, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 16.9 to 20.28
- f_number: 1.6 to 1.74
- half_field_deg: 29.54 to 25.69
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection zoom lens and projection type
image display device". It has 9 elements with 4 aspheric surfaces. The focal length is 16.9 to 20.28
mm at f/1.6 to 1.74, with a half field of 29.54 to 25.69 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/1.6 for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d17 | d19 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 16.9 | 1.6 | 29.54 | 9.911 | 0.994 | 6.767 | 1800 |
| 2 | not given | not given | not given | 5.247 | 5.994 | 6.431 | 1800 |
| 3 | 20.28 | 1.74 | 25.69 | 1.008 | 10.373 | 6.291 | 1800 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.958 | 1.8 | 1.7432 / 49.34 |  |
| 2 | 17.378 | 5.048 | air |  |
| 3 | 23.527 | 2.2 | 1.53116 / 56.04 | asphere |
| 4 | 13.929 | 13.02 | air | asphere |
| 5 | 41.582 | 3 | 1.6727 / 32.10 |  |
| 6 | 141.88 | d6 | air |  |
| 7 | 23.046 | 4.3 | 1.7859 / 44.20 |  |
| 8 | 84.433 | 10 | air |  |
| 9 | infinity | 6.63 | air | stop |
| 10 | -10.117 | 1.2 | 1.83441 / 37.28 | asphere |
| 11 | -14.658 | 0.829 | air | asphere |
| 12 | -22.587 | 1.3 | 1.7552 / 27.51 |  |
| 13 | 63.856 | 0.1 | air |  |
| 14 | 69.186 | 4.4 | 1.59522 / 67.73 |  |
| 15 | -29.359 | 0.2 | air |  |
| 16 | 325.331 | 7 | 1.497 / 81.54 |  |
| 17 | -16.969 | d17 | air |  |
| 18 | 31.996 | 4.2 | 1.62041 / 60.29 |  |
| 19 | 312.595 | d19 | air |  |
| 20 | infinity | 25.75 | 1.5168 / 64.20 | plane plate |
| 21 | infinity | 3.35 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.5508E-05 | 0 | 0 | 0 | 0 |
| 4 | -2.4016 | 4.2318E-05 | -2.7338E-07 | 7.1387E-10 | -1.4059E-12 | 0 |
| 10 | -3.7512 | 2.2219E-04 | -1.5765E-06 | -1.4739E-08 | 2.2127E-10 | -8.2619E-13 |
| 11 | -1.8239 | 5.0496E-04 | -3.6815E-06 | 1.2161E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.9 | mm | 0.22 | printed | Table 7 |
| f_3 | focal length | position 3 | 20.28 | mm | 0.264 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
