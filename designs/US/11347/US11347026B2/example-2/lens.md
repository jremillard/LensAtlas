# Projection zoom lens with an image inside, 20 elements, 8.78 to 8.61 mm, f/2.4

- lens: US11347026B2/example-2
- source: US11347026B2
- example: Example 2, in text.md
- type: projection lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 8.78 to 8.61
- f_number: 2.4
- half_field_deg: 58.37 to 58.86
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Canon from the patent "Imaging optical system and
image projection apparatus". It has 20 elements with 6 aspheric surfaces. The focal length is 8.78
to 8.61 mm at f/2.4, with a half field of 58.37 to 58.86 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d13 | d15 | d19 | d21 | object distance |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.78 | 2.4 | 58.37 | 4.066 | 42.64 | 24.408 | 13.138 | 840 |
| 2 | 8.93 | 2.4 | 57.92 | 5.056 | 42.627 | 22.413 | 14.157 | 480 |
| 3 | 8.61 | 2.4 | 58.86 | 3 | 42.657 | 26.554 | 12.041 | 3600 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.4794 | 4 | 1.51633 / 64.14 |  |
| 2 | 32.1594 | 6.3094 | air |  |
| 3 | 63.7994 | 3.5 | 1.58313 / 59.38 | asphere |
| 4 | 14.416 | 23.5755 | air | asphere |
| 5 | -18.5478 | 1.5 | 1.84666 / 23.78 |  |
| 6 | 113.1304 | 6 | 1.618 / 63.39 |  |
| 7 | -16.0612 | 0.5 | air |  |
| 8 | 114.3355 | 6 | 1.618 / 63.39 |  |
| 9 | -18.7162 | 1.2 | 1.84666 / 23.78 |  |
| 10 | 81.0482 | 6 | 1.618 / 63.39 |  |
| 11 | -28.8496 | 30.0617 | air |  |
| 12 | 125.5471 | 8.4 | 1.80809 / 22.76 |  |
| 13 | -161.646 | d13 | air |  |
| 14 | 44.5676 | 11.5 | 1.90366 / 31.31 | asphere |
| 15 | 303.8072 | d15 | air |  |
| 16 | 1057.1817 | 2.3 | 1.58313 / 59.38 | asphere |
| 17 | 16.2945 | 30.1193 | air | asphere |
| 18 | -1616.0801 | 7.2 | 1.83481 / 42.72 |  |
| 19 | -46.532 | d19 | air | asphere |
| 20 | 48.8448 | 4.7 | 1.53775 / 74.70 |  |
| 21 | 388.9582 | d21 | air |  |
| 22 | 1357.8956 | 1.2 | 1.59349 / 67.00 |  |
| 23 | 23.1051 | 5.3 | 1.84666 / 23.78 |  |
| 24 | 176.0875 | 6.3365 | air |  |
| 25 | infinity | 9.286 | air | stop |
| 26 | -68.8551 | 1.5 | 1.84666 / 23.78 |  |
| 27 | 20.6708 | 7.5 | 1.48749 / 70.24 |  |
| 28 | -20.3262 | 3.2565 | air |  |
| 29 | -16.2733 | 1.5 | 1.90366 / 31.31 |  |
| 30 | 702.5298 | 6.2 | 1.51633 / 64.14 |  |
| 31 | -24.5996 | 0.5 | air |  |
| 32 | -1479.2158 | 9.9416 | 1.43875 / 94.66 |  |
| 33 | -23.8476 | 2.5 | air |  |
| 34 | 64.3242 | 5.8613 | 1.7432 / 49.34 |  |
| 35 | -335.0048 | 7 | air |  |
| 36 | infinity | 38.7 | 1.51633 / 64.14 | plane plate |
| 37 | infinity | 19.5 | 1.84139 / 24.56 | plane plate |
| 38 | infinity | 8.0041 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1.35316 | 1.5608E-05 | -1.47629E-08 | 1.94549E-11 | -1.10889E-14 |
| 4 | -0.56964 | -3.78549E-05 | 1.28206E-07 | -4.04978E-10 | 9.8139E-14 |
| 14 | -0.647274 | -7.70088E-07 | 4.08756E-11 | -1.17367E-13 | 1.03873E-17 |
| 16 | 0 | -1.10339E-05 | -8.30913E-09 | 6.63707E-11 | -9.81702E-14 |
| 17 | -0.603705 | -6.77841E-05 | 1.01013E-07 | -1.50394E-10 | 4.63185E-14 |
| 19 | -0.12251 | 9.43487E-07 | -2.43617E-11 | 3.95374E-13 | 6.34969E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.78 | mm | 0.0351 | printed | Table 2 |
| f_2 | focal length | position 2 | 8.93 | mm | 0.0357 | printed | Table 2 |
| f_3 | focal length | position 3 | 8.61 | mm | 0.0344 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The three positions are the printed projection distances: reference, near and far.
- The table was read by an AI from the text of the patent and traced before it was taken.
