# Wide-angle lens, 12 elements, 24.55 mm, f/1.45

- lens: US7715117B2/example-3
- source: US7715117B2
- example: Numerical Example 3, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.55
- f_number: 1.45
- half_field_deg: 41.39
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast wide-angle lens for single-lens reflex cameras by Canon from the patent "Optical system
and image pickup apparatus using the same". It has 12 elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.063 | 2.994 | 1.83481 / 42.72 | element 1 |
| 2 | 27.01 | 7.815 | air |  |
| 3 | 68.21 | 3 | 1.58313 / 59.40 | element 2 |
| 4 | 24.275 | 7.599 | air | asphere |
| 5 | 108.731 | 4.852 | 1.88300 / 40.76 | element 3 |
| 6 | -108.705 | 1.526 | air |  |
| 7 | -66.658 | 2.5 | 1.49700 / 81.54 | element 4 |
| 8 | 32.662 | 7.321 | 1.83481 / 42.72 | element 5 |
| 9 | -172.465 | 8.84 | air |  |
| 10 | 547.204 | 5.324 | 1.83481 / 42.72 | element 6 |
| 11 | -27.839 | 1.9 | 1.65412 / 39.70 | element 7 |
| 12 | 29.617 | 0.875 | air |  |
| 13 | 25.336 | 5.618 | 1.49700 / 81.54 | element 8 |
| 14 | -411.804 | 4.09 | air |  |
| 15 | infinity | 6.627 | air | stop |
| 16 | -17.992 | 3.205 | 1.80400 / 46.57 | element 9 |
| 17 | -16.912 | 2.15 | 1.80518 / 25.42 | element 10 |
| 18 | -67.13 | 0.25 | air |  |
| 19 | 86.485 | 8.071 | 1.61800 / 63.33 | element 11 |
| 20 | -29.407 | 0.25 | air |  |
| 21 | -231.324 | 5.3 | 1.80400 / 46.57 | element 12, asphere |
| 22 | -37.889 | 38.009 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -6.72766E-06 | -1.54205E-08 | 2.34607E-11 | -6.75849E-14 |
| 21 | 0 | -1.10021E-05 | -3.10945E-09 | -6.17052E-12 | -1.02038E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.55 | mm | 0.0982 | printed | lens table of Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half field follows from the printed image height of 21.64 mm and the focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
