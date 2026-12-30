# Zoom lens, 12 elements, 3.56 to 135.9 mm, f/1.68 to 5.01

- lens: US7755845B2/example-4
- source: US7755845B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.56 to 135.9
- f_number: 1.68 to 5.01
- half_field_deg: 32.3 to 0.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera including the
same". It has 12 elements and 4 aspheric surfaces. The focal length is 3.56 to 135.9 mm at f/1.68 to
5.01, with a half field of 32.3 to 0.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d17 | d22 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.56 | 1.68 | 32.3 | 0.51 | 29.52 | 8.43 | 10.21 | 1.159056 |
| 2 | 35.16 | 2.22 | 3.66 | 22.86 | 7.16 | 2.62 | 16.03 | 1.151336 |
| 3 | 135.9 | 5.01 | 0.95 | 28.44 | 1.6 | 17.48 | 1.16 | 1.076856 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.61 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 41.262 | 5.45 | 1.48749 / 70.2 | element 2 |
| 3 | -325.945 | 0.17 | air |  |
| 4 | 43.324 | 3.4 | 1.48749 / 70.2 | element 3 |
| 5 | 759.715 | 0.17 | air |  |
| 6 | 27.052 | 3.25 | 1.60311 / 60.6 | element 4 |
| 7 | 64.453 | d7 | air |  |
| 8 | 54.592 | 0.7 | 2.0006 / 25.5 | element 5 |
| 9 | 5.983 | 3.51 | air |  |
| 10 | -18.302 | 0.6 | 1.58313 / 59.4 | element 6 |
| 11 | 7.635 | 2.8 | 1.92286 / 18.9 | element 7 |
| 12 | 40.197 | d12 | air |  |
| 13 | infinity | 1.3 | air | stop |
| 14 | 37.58 | 2.69 | 1.58313 / 59.4 | element 8, asphere |
| 15 | 215.489 | 0.5 | air | asphere |
| 16 | 22.721 | 1.47 | 1.48749 / 70.2 | element 9 |
| 17 | 47.528 | d17 | air |  |
| 18 | 14.96 | 2.79 | 1.58313 / 59.4 | element 10, asphere |
| 19 | -52.509 | 0.33 | air | asphere |
| 20 | 263.451 | 0.6 | 1.84666 / 23.8 | element 11 |
| 21 | 13.117 | 3.6 | 1.51742 / 52.4 | element 12 |
| 22 | -16.817 | d22 | air |  |
| 23 | infinity | 0.3 | 1.514 / 70 |  |
| 24 | infinity | 1.51 | air |  |
| 25 | infinity | 0.8 | 1.544 / 60 |  |
| 26 | infinity | 0.6 | air |  |
| 27 | infinity | 0.75 | 1.49 / 70 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0.07355 | -5.614E-05 | 0 | 0 | 0 |
| 15 | 722.6 | -5.758E-05 | 1.438E-07 | 8.105E-09 | -8.501E-11 |
| 18 | -0.7443 | -1.16E-04 | -1.361E-07 | -3.897E-09 | -3.075E-10 |
| 19 | 52.77 | 2.264E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.56 | mm | 0.0142 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 14.69 | mm | 0.0588 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 35.16 | mm | 0.141 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 20.47 | mm | 0.0819 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 135.9 | mm | 0.544 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.77 | mm | 0.068 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** `bf_3` is printed as 5.77 and calculates to 5.57. The focal length is more
  than 130 mm there, so the rounding of the table and a slight refocus move the image by this much.
  The two other positions agree.
