# Zoom lens, 7 elements, 39.9 to 129 mm, f/5.23 to 12

- lens: US6339509B1/example-2
- source: US6339509B1
- example: Example 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.9 to 129
- f_number: 5.23 to 12
- half_field_deg: 27.63 to 9.285
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 7
elements and 4 aspheric surfaces. The focal length is 39.9 to 129 mm at f/5.23 to 12, with a half
field of 27.63 to 9.285 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 39.9 | 5.23 | 27.63 | 1.3 | 15.4437 | 10.4618 |
| 2 | 74.12 | 8.63 | 15.735 | 5.5248 | 7.2327 | 34.2273 |
| 3 | 129 | 12 | 9.285 | 12.2785 | 1 | 65.3325 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.4241 | 3.2 | 1.497 / 81.61 | element 1 |
| 2 | -41.4416 | 0.8 | 1.69895 / 30.05 | element 2 |
| 3 | -90.8209 | d3 | air |  |
| 4 | -16.1776 | 0.8 | 1.83481 / 42.72 | element 3 |
| 5 | 37.1694 | 3 | 1.59551 / 39.23 | element 4 |
| 6 | -30.1045 | 3.25 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 35.0282 | 2.1 | 1.5145 / 63.05 | element 5, asphere |
| 9 | -16.2556 | d9 | air | asphere |
| 10 | -202.7946 | 2.4 | 1.68893 / 31.16 | element 6, asphere |
| 11 | -33.8494 | 3.85 | air | asphere |
| 12 | -11.4234 | 1 | 1.804 / 46.58 | element 7 |
| 13 | -187.8519 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 5.6429 | 4.3684E-05 | 3.8891E-06 | -1.4583E-07 | 5.0827E-09 |
| 9 | -2.2589 | 3.5316E-05 | 4.7201E-06 | -1.9727E-07 | 6.3548E-09 |
| 10 | -10 | 3.2681E-05 | 1.1056E-06 | -2.2126E-08 | 1.2038E-10 |
| 11 | -0.3404 | -2.8972E-05 | 1.24E-06 | -2.5194E-08 | 9.8036E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.9 | mm | 0.16 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 10.4618 | mm | 0.2394 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 74.12 | mm | 0.296 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 34.2273 | mm | 0.44472 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 129 | mm | 0.516 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 65.3325 | mm | 0.774 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
