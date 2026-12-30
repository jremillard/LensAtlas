# Zoom lens, 10 elements, 4.45 to 12.7 mm, f/2.88 to 2.9

- lens: US6721106B2/example-4
- source: US6721106B2
- example: Example 4 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.45 to 12.7
- f_number: 2.88 to 2.9
- half_field_deg: 38.35 to 14.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 10 elements and 5
aspheric surfaces. The focal length is 4.45 to 12.7 mm at f/2.88 to 2.9, with a half field of 38.35
to 14.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.45 | 2.88 | 38.35 | 1.553 | 10.984 | 1.128 | 2.359 | 1.242347 |
| 2 | 7.8 | 2.81 | 23 | 3.953 | 3.778 | 7.052 | 1.241 | 1.284457 |
| 3 | 12.7 | 2.9 | 14.45 | 1.483 | 1 | 12.841 | 0.7 | 1.349252 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.938 | 1 | 1.7433 / 49.22 | element 1 |
| 2 | 5.796 | 3.5 | air |  |
| 3 | 44.528 | 1.8 | 1.522 / 52.2 | element 2, asphere |
| 4 | -104.899 | d4 | air | asphere |
| 5 | -20 | 0.8 | 1.63854 / 55.45 | element 3 |
| 6 | 10.131 | 1.135 | air |  |
| 7 | 13.404 | 2 | 1.84666 / 23.78 | element 4 |
| 8 | 61.168 | d8 | air |  |
| 9 | infinity | 0.6 | air | stop |
| 10 | 11.382 | 2.046 | 1.7725 / 49.77 | element 5 |
| 11 | -52.132 | 0.1 | air |  |
| 12 | 7.001 | 2.783 | 1.7545 / 51.57 | element 6 |
| 13 | -24.543 | 0.01 | 1.514 / 42.83 | element 7 |
| 14 | -24.543 | 0.7 | 1.84666 / 23.78 | element 8 |
| 15 | 6.105 | 1.361 | air |  |
| 16 | -22.829 | 1.641 | 1.522 / 52.2 | element 9, asphere |
| 17 | -17.058 | d17 | air | asphere |
| 18 | -50 | 2.8 | 1.7433 / 49.22 | element 10, asphere |
| 19 | -10.303 | d19 | air |  |
| 20 | infinity | 2 | 1.5168 / 64.2 | filter |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.9527E-04 | 5.7342E-09 | -2.0853E-07 |
| 4 | 0 | -1.7096E-04 | -1.0072E-05 | -1.0753E-07 |
| 16 | 0 | -1.3142E-03 | 9.4352E-05 | -1.2279E-06 |
| 17 | 0 | 1.13E-04 | 1.1926E-04 | -6.039E-08 |
| 18 | 0 | -5.0806E-04 | 2.9779E-06 | -3.8526E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.45 | mm | 0.0178 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 7.8 | mm | 0.0312 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 12.7 | mm | 0.0508 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives an image that moves by 0.11 mm over the zoom range, and focal lengths up to 0.3 %
  off; in example 3 it stays in place. One number may be misprinted by a small amount.
- The table was read by an AI from the text of the patent and traced before it was taken.
