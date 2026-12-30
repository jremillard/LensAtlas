# Zoom lens, 10 elements, 3.6 to 42.6 mm, f/1.66 to 2.46

- lens: US8514498B2/example-2
- source: US8514498B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.6 to 42.6
- f_number: 1.66 to 2.46
- half_field_deg: 34.78 to 2.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
zoom lens". It has 10 elements and 3 aspheric surfaces. The focal length is 3.6 to 42.6 mm at f/1.66
to 2.46, with a half field of 34.78 to 2.99 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 3.6 | 1.66 | 34.78 | 0.5 | 15.74 | 6.88 | 3.15 |
| 2 | 11.89 | 2.13 | 10.7 | 9.43 | 6.81 | 3.63 | 6.4 |
| 3 | 42.6 | 2.46 | 2.99 | 15.14 | 1.1 | 5.91 | 4.12 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.506 | 0.95 | 1.84666 / 23.9 | element 1 |
| 2 | 18.017 | 4.8 | 1.63854 / 55.4 | element 2 |
| 3 | -131.671 | 0.17 | air |  |
| 4 | 17.081 | 2.58 | 1.83481 / 42.7 | element 3 |
| 5 | 55.002 | d5 | air |  |
| 6 | 217.822 | 0.55 | 1.883 / 40.8 | element 4 |
| 7 | 5.243 | 2.08 | air |  |
| 8 | -16.069 | 0.55 | 1.7725 / 49.6 | element 5 |
| 9 | 9.946 | 0.69 | air |  |
| 10 | 10.564 | 1.18 | 2.10467 / 16.7 | element 6 |
| 11 | 34.028 | d11 | air |  |
| 12 | infinity | 0.9 | air | stop |
| 13 | 7.139 | 3.02 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -45.493 | 0.13 | air | asphere |
| 15 | 7.847 | 0.55 | 1.84666 / 23.9 | element 8 |
| 16 | 5.568 | d16 | air |  |
| 17 | 12.138 | 3.01 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -6.185 | 0.5 | 1.84666 / 23.8 | element 10 |
| 19 | -10.906 | d19 | air |  |
| 20 | infinity | 1.86 | 1.51633 / 64.1 |  |
| 21 | infinity | 4.06 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | -1.6096 | 2.86941E-04 | 0 | 9.68112E-05 | 0 | -4.80627E-06 | 0 | 7.83192E-08 |
| 14 | -105.571 | -9.66093E-05 | 0 | 2.71824E-05 | 0 | -3.52093E-06 | 0 | 7.47196E-08 |
| 17 | 1.9466 | 0 | -3.58487E-04 | 0 | 3.34266E-05 | 0 | -3.78002E-06 | 0 |

| surface | A10 |
|---|---|
| 13 | 0 |
| 14 | 0 |
| 17 | 1.51504E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.6 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.44 | mm | 0.0338 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 34.78 deg, position 1 | 2.25 | mm | 0.045 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 11.89 | mm | 0.0476 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.69 | mm | 0.0468 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 42.6 | mm | 0.17 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.41 | mm | 0.0376 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
