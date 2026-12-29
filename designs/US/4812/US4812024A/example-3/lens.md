# Zoom lens, 14 elements, 1 to 5.6 mm, f/1.4 to 1.9

- lens: US4812024A/example-3
- source: US4812024A
- example: Example 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 5.6
- f_number: 1.4 to 1.9
- half_field_deg: 23.8 to 4.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 1 to 5.6 mm at f/1.4 to 1.9, with a half field of 23.8 to 4.55
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 23.8 | 0.1256 | 2.2294 | 0.2141 | 0.785931 |
| 2 | 5.6 | 1.9 | 4.55 | 2.154 | 0.2614 | 0.1537 | 0.787948 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.793 | 0.134 | 1.80518 / 25.4 | element 1 |
| 2 | 3.503 | 0.569 | 1.51633 / 64.1 | element 2 |
| 3 | -10.463 | 0.016 | air |  |
| 4 | 2.804 | 0.397 | 1.60311 / 60.7 | element 3 |
| 5 | 12.784 | d5 | air |  |
| 6 | 10.092 | 0.086 | 1.713 / 53.8 | element 4 |
| 7 | 1.247 | 0.299 | air |  |
| 8 | -1.632 | 0.086 | 1.713 / 53.8 | element 5 |
| 9 | 1.72 | 0.268 | 1.80518 / 25.4 | element 6 |
| 10 | -204.843 | d10 | air |  |
| 11 | -2.609 | 0.096 | 1.713 / 53.8 | element 7 |
| 12 | -33.052 | d12 | air |  |
| 13 | 22.168 | 0.387 | 1.713 / 53.8 | element 8 |
| 14 | -2.037 | 0.107 | air |  |
| 15 | infinity | 0.215 | air | stop |
| 16 | 4.745 | 0.268 | 1.65844 / 50.9 | element 9 |
| 17 | -8.724 | 0.19 | air |  |
| 18 | -2.084 | 0.107 | 1.80518 / 25.4 | element 10 |
| 19 | -5.021 | 0.016 | air |  |
| 20 | 3.134 | 0.268 | 1.63854 / 55.4 | element 11 |
| 21 | -48.809 | 1.397 | air |  |
| 22 | 5.383 | 0.086 | 1.80518 / 25.4 | element 12 |
| 23 | 1.798 | 0.115 | air |  |
| 24 | 4.523 | 0.311 | 1.51633 / 64.1 | element 13 |
| 25 | -2.536 | 0.016 | air |  |
| 26 | 2.917 | 0.279 | 1.51633 / 64.1 | element 14 |
| 27 | -6.661 | 0.43 | air |  |
| 28 | infinity | 0.591 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 5.6 | mm | 0.05 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 5.54989). The
  patent means something else, or the number was misread.
