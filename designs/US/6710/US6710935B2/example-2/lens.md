# Compact camera zoom lens, 39-116 mm, example 2

- lens: US6710935B2/example-2
- source: US6710935B2
- example: Example 2 in text.md
- type: compact camera zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 116.181
- f_number: 5.39 to 12.58
- half_field_deg: 28.3 to 10.4
- wavelength_um: 0.5876
- reading: AI

## Description

A compact camera zoom lens by Olympus Corporation from the patent "Zoom optical system and camera
using the same". It has 8 elements and 4 aspheric surfaces. The focal length is 39 to 116.181 mm at
f/5.39 to 12.58, with a half field of 28.3 to 10.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 39 | 5.39 | 28.3 | 3.03 | 10.68 | 8.76 |
| 2 | 66.1 | 8 | 17.6 | 7.82 | 5.9 | 23.71 |
| 3 | 116.181 | 12.58 | 10.4 | 11.29 | 2.42 | 50.77 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.525 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | -57.107 | 0.2 | air |  |
| 3 | 18.026 | 3.13 | 1.497 / 81.54 | element 2 |
| 4 | -313.711 | d4 | air |  |
| 5 | -16.589 | 1 | 1.801 / 34.97 | element 3 |
| 6 | 26.787 | 0.2 | air |  |
| 7 | 12.954 | 3.4 | 1.60342 / 38.03 | element 4 |
| 8 | -10.075 | 1 | 1.788 / 47.37 | element 5 |
| 9 | -40.238 | 0.2 | air |  |
| 10 | 68.571 | 2.5 | 1.58313 / 59.38 | element 6, asphere |
| 11 | -14.119 | 0.8 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | -71.996 | 2.5 | 1.58423 / 30.49 | element 7, asphere |
| 14 | -72.817 | 4.26 | air | asphere |
| 15 | -9 | 1.5 | 1.741 / 52.64 | element 8 |
| 16 | -39.797 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | 1.2762E-05 | -4.97238E-06 | 1.26964E-06 | -7.7296E-08 | 1.86719E-09 |
| 11 | 0 | 1.67908E-04 | 4.54365E-06 | -3.30046E-07 | 4.20568E-08 | -1.47647E-09 |
| 13 | 0 | -1.51277E-06 | -5.88937E-06 | 3.27424E-07 | -5.75712E-09 | 4.01059E-11 |
| 14 | 0 | -1.60937E-04 | -2.12396E-06 | 8.28497E-08 | -1.00913E-09 | 5.77901E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.76 | mm | 0.234 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 66.1 | mm | 0.264 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 23.71 | mm | 0.3966 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 116.181 | mm | 0.465 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 50.77 | mm | 0.697086 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two signs corrected: `A12` of surface 10 is printed as -1.86719e-9 and of surface 11 as
  +1.47647e-9. With them the rays at the edge of the full aperture go astray; with +1.86719e-9 and
  -1.47647e-9 they meet at all three positions. The signs then alternate along each row, as they do
  on these surfaces in the other examples. The page image was not available for a second look.
- The table was read by an AI from the text of the patent and traced before it was taken.
