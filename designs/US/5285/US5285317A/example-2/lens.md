# Zoom lens, 11 elements, 6.69 to 50.47 mm, f/1.4 to 2.13

- lens: US5285317A/example-2
- source: US5285317A
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.69 to 50.47
- f_number: 1.4 to 2.13
- half_field_deg: 25.21 to 3.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements and
2 aspheric surfaces. The focal length is 6.69 to 50.47 mm at f/1.4 to 2.13, with a half field of
25.21 to 3.57 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.69 | 1.4 | 25.21 | 1 | 11.812 | 2.466 | 2.128 | 0.09983067 |
| 2 | 18.78 | 1.49 | 9.53 | 9.638 | 6.168 | 6.715 | 3.523 | 0.1081469 |
| 3 | 50.47 | 2.13 | 3.57 | 14.35 | 1 | 14.406 | 1 | 0.1004654 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.2819 | 1 | 1.84666 / 23.88 | element 1 |
| 2 | 24.5517 | 5.1 | 1.60311 / 60.7 | element 2 |
| 3 | -68.8981 | 0.15 | air |  |
| 4 | 19.6834 | 3.2 | 1.60311 / 60.7 | element 3 |
| 5 | 55.3377 | d5 | air |  |
| 6 | 43.4657 | 0.9 | 1.6935 / 53.23 | element 4 |
| 7 | 7.4173 | 2 | air |  |
| 8 | -8.7246 | 0.8 | 1.6935 / 53.23 | element 5 |
| 9 | 10.7211 | 2.3 | 1.84666 / 23.88 | element 6 |
| 10 | 74.0414 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 10.1707 | 4.1 | 1.6935 / 53.23 | element 7, asphere |
| 13 | -51.2962 | 0.2 | air |  |
| 14 | 14.385 | 3 | 1.744 / 44.73 | element 8 |
| 15 | -99.3361 | 0.2 | air |  |
| 16 | 128.4664 | 0.9 | 1.76182 / 26.55 | element 9 |
| 17 | 6.6124 | d17 | air |  |
| 18 | 10.3061 | 4.8 | 1.6935 / 53.23 | element 10, asphere |
| 19 | -13.1378 | 1 | 1.84666 / 23.88 | element 11 |
| 20 | -38.1228 | d20 | air |  |
| 21 | infinity | 5.1 | 1.54771 / 62.83 |  |
| 22 | infinity | 1.21 | air |  |
| 23 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -1.8935E-04 | -2.3305E-07 | -1.3264E-08 |
| 18 | 0 | -1.3448E-04 | 1.8898E-06 | -4.0886E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.69 | mm | 0.0268 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 18.78 | mm | 0.0751 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 50.47 | mm | 0.202 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 18.4115). The
  patent prints spaces for this position that do not give them.
