# Zoom lens, 14 elements, 1 to 7.6 mm, f/1.4 to 2.2

- lens: US4892397A/example-5
- source: US4892397A
- example: Example 5, in text.md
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
| 1 | 1 | 1.4 | 25.4 | 0.11 | 2.46 | 0.28 | 0.901982 |
| 2 | 2.76 | not given | not given | 1.59 | 0.59 | 0.67 | 0.90139 |
| 3 | 7.6 | 2.2 | 3.55 | 2.39 | 0.37 | 0.08 | 0.893596 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.54 | 0.16 | 1.80518 / 25.4 | element 1 |
| 2 | 3.75 | 0.66 | 1.60311 / 60.7 | element 2 |
| 3 | -9.54 | 0.01 | air |  |
| 4 | 3.05 | 0.39 | 1.6968 / 55.5 | element 3 |
| 5 | 8.52 | d5 | air |  |
| 6 | 15.52 | 0.08 | 1.7725 / 49.6 | element 4 |
| 7 | 1.28 | 0.34 | air |  |
| 8 | -1.55 | 0.07 | 1.6968 / 55.5 | element 5 |
| 9 | 1.55 | 0.23 | 1.84666 / 23.9 | element 6 |
| 10 | 61.61 | d10 | air |  |
| 11 | -2.57 | 0.1 | 1.6968 / 55.5 | element 7 |
| 12 | -23.46 | d12 | air |  |
| 13 | 11.39 | 0.47 | 1.63854 / 55.4 | element 8 |
| 14 | -2.22 | 0.08 | air |  |
| 15 | infinity | 0.17 | air | stop |
| 16 | 3.93 | 0.49 | 1.60311 / 60.7 | element 9 |
| 17 | -3.93 | 0.16 | air |  |
| 18 | -2.1 | 0.13 | 1.80518 / 25.4 | element 10 |
| 19 | -35.02 | 0.01 | air |  |
| 20 | 2.33 | 0.53 | 1.58267 / 46.4 | element 11 |
| 21 | -7.16 | 1.42 | air |  |
| 22 | -36.12 | 0.08 | 1.834 / 37.2 | element 12 |
| 23 | 1.43 | 0.14 | air |  |
| 24 | 6.69 | 0.24 | 1.49831 / 65 | element 13 |
| 25 | -2.46 | 0.01 | air |  |
| 26 | 1.52 | 0.36 | 1.56384 / 60.7 | element 14 |
| 27 | -7.33 | 0.42 | air |  |
| 28 | infinity | 0.34 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 2.76 | mm | 0.011 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.05 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 2.77527), `f_3`
  (calculated 7.65694). The printed spaces have only two decimals.
