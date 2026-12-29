# Zoom lens, 14 elements, 1 to 7.6 mm, f/1.4 to 2.2

- lens: US4892397A/example-3
- source: US4892397A
- example: Example 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 1.4 to 2.2
- half_field_deg: 25.4 to 3.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Photographic lens having ghost image
prevented from appearing". It has 14 elements with spherical surfaces only. The focal length is 1 to
7.6 mm at f/1.4 to 2.2, with a half field of 25.4 to 3.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 25.4 | 0.11 | 2.44 | 0.27 | 0.947845 |
| 2 | 3.41 | not given | not given | 1.79 | 0.37 | 0.66 | 0.94948 |
| 3 | 7.6 | 2.2 | 3.55 | 2.39 | 0.36 | 0.08 | 0.933218 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.18 | 0.16 | 1.80518 / 25.4 | element 1 |
| 2 | 3.7 | 0.66 | 1.60311 / 60.7 | element 2 |
| 3 | -9.65 | 0.01 | air |  |
| 4 | 3.08 | 0.39 | 1.6968 / 55.5 | element 3 |
| 5 | 8.62 | d5 | air |  |
| 6 | 13.66 | 0.08 | 1.7725 / 49.6 | element 4 |
| 7 | 1.26 | 0.35 | air |  |
| 8 | -1.52 | 0.07 | 1.6968 / 55.5 | element 5 |
| 9 | 1.52 | 0.24 | 1.84666 / 23.9 | element 6 |
| 10 | 134.86 | d10 | air |  |
| 11 | -2.55 | 0.1 | 1.6968 / 55.5 | element 7 |
| 12 | -21.72 | d12 | air |  |
| 13 | 11.34 | 0.49 | 1.60311 / 60.7 | element 8 |
| 14 | -2.07 | 0.08 | air |  |
| 15 | infinity | 0.17 | air | stop |
| 16 | 2.9 | 0.44 | 1.60311 / 60.7 | element 9 |
| 17 | -8.5 | 0.23 | air |  |
| 18 | -2.14 | 0.13 | 1.80518 / 25.4 | element 10 |
| 19 | -31.91 | 0.01 | air |  |
| 20 | 2.55 | 0.52 | 1.58267 / 46.4 | element 11 |
| 21 | -5.29 | 1.37 | air |  |
| 22 | -25.78 | 0.08 | 1.834 / 37.2 | element 12 |
| 23 | 1.46 | 0.14 | air |  |
| 24 | 6.49 | 0.25 | 1.49831 / 65 | element 13 |
| 25 | -2.36 | 0.01 | air |  |
| 26 | 1.52 | 0.38 | 1.56384 / 60.7 | element 14 |
| 27 | -8.25 | 0.42 | air |  |
| 28 | infinity | 0.34 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 3.41 | mm | 0.0136 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.05 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 3.39374). The
  printed spaces have only two decimals.
