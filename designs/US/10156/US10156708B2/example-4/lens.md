# Projection zoom lens, 9 elements, 16.9 to 20.28 mm, f/1.6 to 1.72

- lens: US10156708B2/example-4
- source: US10156708B2
- example: Example 4, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 16.9 to 20.28
- f_number: 1.6 to 1.72
- half_field_deg: 30.16 to 25.88
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection zoom lens and projection type
image display device". It has 9 elements with 4 aspheric surfaces. The focal length is 16.9 to 20.28
mm at f/1.6 to 1.72, with a half field of 30.16 to 25.88 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d16 | object distance |
|---|---|---|---|---|---|---|
| 1 | 16.9 | 1.6 | 30.16 | 12.521 | 1 | 1800 |
| 2 | not given | not given | not given | 6.262 | 3.598 | 1800 |
| 3 | 20.28 | 1.72 | 25.88 | 1.047 | 6.197 | 1800 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.246 | 2.2 | 1.53116 / 56.04 | asphere |
| 2 | 17.782 | 6.747 | air | asphere |
| 3 | -63.838 | 1.5 | 1.801 / 34.97 |  |
| 4 | 27.213 | 6.296 | air |  |
| 5 | 49.049 | 5.2 | 1.72825 / 28.46 |  |
| 6 | -74.58 | d6 | air |  |
| 7 | 23.537 | 4.6 | 1.63854 / 55.38 |  |
| 8 | -1900.229 | 13.039 | air |  |
| 9 | infinity | 2.8 | air | stop |
| 10 | -12.005 | 1.2 | 1.8322 / 40.10 | asphere |
| 11 | -18.458 | 1.474 | air | asphere |
| 12 | -14.9 | 1.3 | 1.76182 / 26.52 |  |
| 13 | -135.656 | 4.8 | 1.59522 / 67.73 |  |
| 14 | -15.82 | 0.2 | air |  |
| 15 | 208.758 | 7.2 | 1.497 / 81.54 |  |
| 16 | -19.13 | d16 | air |  |
| 17 | 53.418 | 3.8 | 1.62041 / 60.29 |  |
| 18 | -2354.845 | 6 | air |  |
| 19 | infinity | 25.75 | 1.5168 / 64.20 | plane plate |
| 20 | infinity | 3.35 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.2692E-06 | -3.1379E-08 | 7.134E-11 | 0 | 0 |
| 2 | -0.4943 | -3.8315E-06 | -7.8162E-08 | -1.5588E-11 | 2.3954E-13 | 0 |
| 10 | -3.6972 | 2.1313E-04 | -2.9179E-06 | 1.7048E-08 | -1.3996E-10 | 8.0145E-13 |
| 11 | -7.1228 | 3.1121E-04 | -2.2787E-06 | 6.8914E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.9 | mm | 0.22 | printed | Table 10 |
| f_3 | focal length | position 3 | 20.28 | mm | 0.264 | printed | Table 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is about 1 % shorter than the printed range, which is the same in all examples
  and rounded; the lens is sharp as tabulated.
- The table was read by an AI from the text of the patent and traced before it was taken.
