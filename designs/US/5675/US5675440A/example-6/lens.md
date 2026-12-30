# Zoom lens, 10 elements, 38.84 to 145.73 mm, f/4.66 to 8.25

- lens: US5675440A/example-6
- source: US5675440A
- example: Example 6 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.84 to 145.73
- f_number: 4.66 to 8.25
- half_field_deg: 29.08 to 8.43
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Photographic lens". It has 10 elements and
2 aspheric surfaces. The focal length is 38.84 to 145.73 mm at f/4.66 to 8.25, with a half field of
29.08 to 8.43 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 38.84 | 4.66 | 29.08 | 4.321 | 22.448 | 6.881731 |
| 2 | 74.38 | 6.15 | 16.19 | 29.658 | 10.657 | 28.93545 |
| 3 | 145.73 | 8.25 | 8.43 | 42.839 | 1.971 | 73.59831 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -38.1083 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | -53.0255 | 0.2 | air |  |
| 3 | 127.8801 | 3.791 | 1.54771 / 62.83 | element 2 |
| 4 | -57.8439 | d4 | air |  |
| 5 | -29.199 | 1.2 | 1.696797 / 55.52 | element 3, asphere |
| 6 | 15.2142 | 2.823 | 1.755502 / 25.07 | element 4 |
| 7 | 134.5227 | 3.035 | air |  |
| 8 | 24.6491 | 3.146 | 1.48749 / 70.2 | element 5 |
| 9 | -37.2112 | 1.2 | 1.84666 / 23.78 | element 6 |
| 10 | 38.622 | 0.738 | air |  |
| 11 | -389.1359 | 2.984 | 1.638539 / 55.38 | element 7 |
| 12 | -16.7335 | 0.2 | air |  |
| 13 | 29.0707 | 2.697 | 1.52542 / 55.78 | element 8 |
| 14 | 294.8227 | d14 | air |  |
| 15 | -69.4417 | 4.1 | 1.784702 / 26.22 | element 9 |
| 16 | -27.7015 | 3.404 | air | asphere |
| 17 | -18.1374 | 2 | 1.7865 / 50 | element 10 |
| 18 | 107.8747 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.93445E-05 | -1.50253E-07 | 1.92682E-10 | -1.60987E-11 |
| 16 | 0 | -9.46178E-06 | -4.54434E-08 | 2.36569E-10 | -6.10403E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.84 | mm | 0.155 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 74.38 | mm | 0.298 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 145.73 | mm | 0.583 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the term A4 of surface 5 is -0.293445E-4, the patent text has lost the minus
  sign. Without it the light from the axis misses the common point by up to 2 mm, with it the lens
  is sharp at all three positions. Example 7 has the minus sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
