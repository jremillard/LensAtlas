# Zoom lens, 14 elements, 1 to 5.952 mm

- lens: US4525036A/example-9
- source: US4525036A
- example: Example 9, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.952
- f_number: not given
- half_field_deg: 25.95 to 4.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tokyo Shibaura Denki Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements
with spherical surfaces only. The focal length is 1 to 5.952 mm, with a half field of 25.95 to 4.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | 25.95 | 0.129 | 4.122 | 0.426 | 0.090927 |
| 2 | 2.849 | not given | not given | 2.808 | 1.054 | 0.815 | 0.090936 |
| 3 | 5.952 | not given | 4.7 | 3.952 | 0.355 | 0.37 | 0.089546 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.398 | 0.32 | 1.80518 / 25.4 | element 1 |
| 2 | 5.779 | 1.21 | 1.51633 / 64.1 | element 2 |
| 3 | -20.034 | 0.02 | air |  |
| 4 | 5.485 | 0.74 | 1.60311 / 60.7 | element 3 |
| 5 | 34.404 | d5 | air |  |
| 6 | 25.396 | 0.15 | 1.7725 / 49.6 | element 4 |
| 7 | 2.226 | 0.53 | air |  |
| 8 | -2.763 | 0.13 | 1.6968 / 55.5 | element 5 |
| 9 | 2.763 | 0.39 | 1.84666 / 23.9 | element 6 |
| 10 | -51.376 | d10 | air |  |
| 11 | -3.216 | 0.13 | 1.6968 / 55.5 | element 7 |
| 12 | -26.708 | d12 | air |  |
| 13 | infinity | 0.16 | air | stop |
| 14 | 10.937 | 0.61 | 1.6968 / 55.5 | element 8 |
| 15 | -3.502 | 0.13 | air |  |
| 16 | 3.624 | 0.49 | 1.6968 / 55.5 | element 9 |
| 17 | -76.793 | 0.31 | air |  |
| 18 | -3.317 | 0.15 | 1.80518 / 25.4 | element 10 |
| 19 | -15.134 | 0.02 | air |  |
| 20 | 1.96 | 0.61 | 1.6968 / 55.5 | element 11 |
| 21 | 6.157 | 0.41 | air |  |
| 22 | 4.039 | 0.15 | 1.80518 / 25.4 | element 12 |
| 23 | 1.357 | 0.42 | air |  |
| 24 | 4.135 | 0.43 | 1.60311 / 60.7 | element 13 |
| 25 | -4.67 | 0.02 | air |  |
| 26 | 2.195 | 0.37 | 1.6968 / 55.5 | element 14 |
| 27 | 7.16 | 0.86 | air |  |
| 28 | infinity | 0.73 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.096 | mm | 0.006 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 2.849 | mm | 0.0114 | printed | lens table of Example 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.096 | mm | 0.006 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 5.952 | mm | 0.0238 | printed | lens table of Example 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.096 | mm | 0.006 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 0.0895464).
  The patent means something else, or the number was misread.
