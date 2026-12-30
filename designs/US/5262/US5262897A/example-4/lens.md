# Zoom lens, 9 elements, 28.7 to 82 mm, f/4.5 to 7.2

- lens: US5262897A/example-4
- source: US5262897A
- example: Example 4 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 82
- f_number: 4.5 to 7.2
- half_field_deg: 36.95 to 14.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 28.7 to 82 mm at f/4.5 to 7.2, with a half field of 36.95 to
14.75 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 28.7 | 4.5 | 36.95 | 23.563 | 0.92 | 10.04037 |
| 2 | 48.5 | 5.7 | 24 | 10.515 | 12.861 | 9.000196 |
| 3 | 82 | 7.2 | 14.75 | 1 | 23.988 | 19.48911 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -118.4316 | 1.804 | 1.83481 / 42.72 | element 1 |
| 2 | 19.1453 | 3.013 | air |  |
| 3 | 29.9051 | 5 | 1.72825 / 28.46 | element 2, asphere |
| 4 | -1886.6195 | d4 | air |  |
| 5 | 19.1711 | 3.5 | 1.58313 / 59.36 | element 3 |
| 6 | -29.3131 | 1.5 | 1.80518 / 25.43 | element 4 |
| 7 | -69.6547 | 1 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 17.4853 | 4.036 | 1.49831 / 65.03 | element 5 |
| 10 | -24.6204 | 2.0191 | 1.83481 / 42.72 | element 6 |
| 11 | 44.0568 | 5.8025 | air |  |
| 12 | -268.2378 | 3 | 1.5927 / 35.29 | element 7 |
| 13 | -32.4737 | 9.5589 | air | asphere |
| 14 | -9.7335 | 1 | 1.72916 / 54.68 | element 8 |
| 15 | -29.4775 | d15 | air |  |
| 16 | -65.3015 | 4.5 | 1.6228 / 57.06 | element 9 |
| 17 | -30.178 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.0635E-05 | 2.3273E-08 | 4.7073E-11 |
| 13 | 0 | 2.1333E-05 | 7.2304E-09 | -2.4293E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 48.5 | mm | 0.194 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 82 | mm | 0.328 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed back focal lengths, 10.3, 8.9 and 19.5 mm, are rounded or slightly off.
- The table was read by an AI from the text of the patent and traced before it was taken.
