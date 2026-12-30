# Zoom lens, 8 elements, 36.2 to 101.15 mm, f/4.65 to 6.73

- lens: US5272566A/example-1
- source: US5272566A
- example: Example 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 101.15
- f_number: 4.65 to 6.73
- half_field_deg: 30.06 to 11.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Varifocal lens system". It has 8 elements
and 3 aspheric surfaces. The focal length is 36.2 to 101.15 mm at f/4.65 to 6.73, with a half field
of 30.06 to 11.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.65 | 30.06 | 4.058 | 14.921 | 6.999 |
| 2 | 60.5 | 5.59 | 19.32 | 15.078 | 7.422 | 24.102 |
| 3 | 101.15 | 6.73 | 11.95 | 19.899 | 2 | 54.471 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.2651 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 18.6495 | 0.15 | air |  |
| 3 | 17.453 | 3 | 1.6968 / 56.49 | element 2 |
| 4 | 35.7961 | d4 | air |  |
| 5 | -23.3137 | 2 | 1.84666 / 23.78 | element 3, asphere |
| 6 | -9.8545 | 1.2058 | 1.8044 / 39.58 | element 4 |
| 7 | 249.8531 | 0.8 | air |  |
| 8 | infinity | 2.474 | air | stop |
| 9 | 15.0672 | 3.0499 | 1.80518 / 25.43 | element 5 |
| 10 | 8.464 | 5.5 | 1.617 / 62.79 | element 6 |
| 11 | -21.5967 | d11 | air | asphere |
| 12 | -18.5056 | 3.004 | 1.84666 / 23.78 | element 7, asphere |
| 13 | -14.5515 | 2.2 | air |  |
| 14 | -12.6494 | 1.4 | 1.6968 / 56.49 | element 8 |
| 15 | -307.3199 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.392E-05 | -1.5252E-07 | 6.0912E-09 | -1.3008E-10 |
| 11 | 0 | 4.921E-05 | 3.5432E-07 | -1.222E-08 | 1.438E-10 |
| 12 | 0 | 1.8776E-05 | 8.9474E-08 | -3.8737E-10 | 4.0684E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6.999 | mm | 0.2172 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 24.102 | mm | 0.363 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 101.15 | mm | 0.405 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 54.471 | mm | 0.6069 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two misprints of the patent text are corrected here: the index of surface 6 is 1.8044, the patent
  text has 2.80440; the index of surface 9 is 1.80518, the patent text has 2.80518. With this number
  the printed focal lengths and back focuses follow at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
