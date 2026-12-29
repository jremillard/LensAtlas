# Zoom lens, 14 elements, 1 to 7.329 mm, f/1.6

- lens: US4525036A/example-4
- source: US4525036A
- example: Example 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.329
- f_number: 1.6
- half_field_deg: 27.8 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tokyo Shibaura Denki Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements
with spherical surfaces only. The focal length is 1 to 7.329 mm at f/1.6, with a half field of 27.8
to 4.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.6 | 27.8 | 0.123 | 3.338 | 0.281 | 0.637546 |
| 2 | 3.494 | 1.6 | not given | 2.372 | 0.681 | 0.688 | 0.637804 |
| 3 | 7.329 | 1.6 | 4.1 | 3.113 | 0.278 | 0.351 | 0.638405 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.825 | 0.25 | 1.80518 / 25.4 | element 1 |
| 2 | 4.544 | 0.94 | 1.60311 / 60.7 | element 2 |
| 3 | -16.371 | 0.01 | air |  |
| 4 | 3.929 | 0.5 | 1.62299 / 58.2 | element 3 |
| 5 | 13.856 | d5 | air |  |
| 6 | 28.552 | 0.11 | 1.834 / 37.2 | element 4 |
| 7 | 1.559 | 0.43 | air |  |
| 8 | -1.83 | 0.1 | 1.6968 / 55.5 | element 5 |
| 9 | 2.012 | 0.31 | 1.84666 / 23.9 | element 6 |
| 10 | -17.394 | d10 | air |  |
| 11 | -2.568 | 0.1 | 1.6968 / 55.5 | element 7 |
| 12 | -29.89 | d12 | air |  |
| 13 | infinity | 0.12 | air | stop |
| 14 | 8.365 | 0.45 | 1.6968 / 55.5 | element 8 |
| 15 | -2.733 | 0.11 | air |  |
| 16 | 4.576 | 0.37 | 1.60311 / 60.7 | element 9 |
| 17 | -7.34 | 0.16 | air |  |
| 18 | -2.513 | 0.12 | 1.84666 / 23.9 | element 10 |
| 19 | -6.504 | 0.01 | air |  |
| 20 | 1.808 | 0.57 | 1.58913 / 61 | element 11 |
| 21 | -38.918 | 1.01 | air |  |
| 22 | -3.414 | 0.1 | 1.834 / 37.2 | element 12 |
| 23 | 1.291 | 0.13 | air |  |
| 24 | 9.168 | 0.26 | 1.49831 / 65 | element 13 |
| 25 | -2.033 | 0.01 | air |  |
| 26 | 1.49 | 0.49 | 1.51633 / 64.1 | element 14 |
| 27 | -4.647 | 0.48 | air |  |
| 28 | infinity | 0.57 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.632 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 3.494 | mm | 0.014 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.632 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 7.329 | mm | 0.0293 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.632 | mm | 0.006 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 0.638405). The
  patent means something else, or the number was misread.
