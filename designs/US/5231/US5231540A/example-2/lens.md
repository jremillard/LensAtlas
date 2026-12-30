# Zoom lens, 10 elements, 4.635 to 26.19 mm, f/1.21 to 1.85

- lens: US5231540A/example-2
- source: US5231540A
- example: Example 2 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.635 to 26.19
- f_number: 1.21 to 1.85
- half_field_deg: 24.35 to 4.585
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 10
elements and 3 aspheric surfaces. The focal length is 4.635 to 26.19 mm at f/1.21 to 1.85, with a
half field of 24.35 to 4.585 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d13 | d15 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.635 | 1.21 | 24.35 | 0.7 | 9.536 | 2.6177 | 1.8379 | 1.005057 |
| 2 | 11.023 | 1.35 | 10.8 | 5.4874 | 4.7486 | 1.33 | 3.1256 | 1.005049 |
| 3 | 26.19 | 1.85 | 4.585 | 9.236 | 1 | 2.4191 | 2.0365 | 1.005061 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.1382 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 9.4081 | 6.395 | 1.58913 / 61.18 | element 2 |
| 3 | -45.198 | d3 | air | asphere |
| 4 | 125.1694 | 0.8 | 1.6968 / 55.52 | element 3 |
| 5 | 5.3509 | 1.568 | air |  |
| 6 | -7.3911 | 0.8 | 1.618 / 63.38 | element 4 |
| 7 | 6.216 | 1.669 | 1.84666 / 23.78 | element 5 |
| 8 | 22.4163 | d8 | air |  |
| 9 | infinity | 1.1 | air | stop |
| 10 | 6 | 5.402 | 1.58913 / 61.18 | element 6, asphere |
| 11 | -17.7551 | 0.031 | air |  |
| 12 | 57.453 | 0.8 | 1.84666 / 23.78 | element 7 |
| 13 | 7.2808 | d13 | air |  |
| 14 | 7.012 | 3.89 | 1.56384 / 60.69 | element 8, asphere |
| 15 | -9.7668 | d15 | air |  |
| 16 | infinity | 4 | 1.51633 / 64.15 | element 9 |
| 17 | infinity | 1 | air |  |
| 18 | infinity | 0.79 | 1.48749 / 70.2 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 6.6482E-05 | 8.5614E-08 | -1.1304E-08 | 1.1999E-10 |
| 10 | 0 | -5.3816E-04 | -2.6993E-05 | 8.9122E-07 | -2.7294E-08 |
| 14 | 0 | -1.0114E-03 | -1.856E-05 | 5.0994E-07 | -7.9841E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.635 | mm | 0.0185 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 11.023 | mm | 0.0441 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 26.19 | mm | 0.105 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
