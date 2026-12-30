# Zoom lens, 12 elements, 5.15 to 14.55 mm, f/1.6 to 2.7

- lens: US5253113A/example-3
- source: US5253113A
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.15 to 14.55
- f_number: 1.6 to 2.7
- half_field_deg: 37.85 to 15.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide-angle zoom lens having five lens units".
It has 12 elements with spherical surfaces only. The focal length is 5.15 to 14.55 mm at f/1.6 to
2.7, with a half field of 37.85 to 15.35 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d12 | d16 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 1.6 | 37.85 | 12.92 | 14.68 | 2.74 | 14.8 | 2 | 10.675564 |
| 2 | 14.55 | 2.7 | 15.35 | 15.02 | 1.57 | 13.75 | 1.45 | 15.35 | 10.708446 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.41 | 1.7 | 1.7725 / 49.6 | element 1 |
| 2 | 12.85 | 6.56 | air |  |
| 3 | 30.99 | 1.5 | 1.7725 / 49.6 | element 2 |
| 4 | 16.82 | d4 | air |  |
| 5 | -15.72 | 0.8 | 1.7725 / 49.6 | element 3 |
| 6 | 16.39 | 2.5 | 1.84666 / 23.8 | element 4 |
| 7 | -100.96 | d7 | air |  |
| 8 | 80.74 | 0.8 | 1.84666 / 23.8 | element 5 |
| 9 | 13.92 | 4.2 | 1.53172 / 48.9 | element 6 |
| 10 | -33.87 | 0.15 | air |  |
| 11 | 22.34 | 3.5 | 1.6968 / 55.5 | element 7 |
| 12 | -44.73 | d12 | air |  |
| 13 | infinity | 2.2 | air | stop |
| 14 | -47.16 | 0.8 | 1.7725 / 49.6 | element 8 |
| 15 | 12.03 | 2.8 | 1.76182 / 26.5 | element 9 |
| 16 | 27.14 | d16 | air |  |
| 17 | 35.49 | 3.4 | 1.6968 / 55.5 | element 10 |
| 18 | -26.64 | 0.15 | air |  |
| 19 | 21.43 | 5.2 | 1.60311 / 60.7 | element 11 |
| 20 | -16.52 | 0.8 | 1.84666 / 23.8 | element 12 |
| 21 | 373.22 | d21 | air |  |
| 22 | infinity | 6 | 1.51633 / 64.1 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.67 | mm | 0.0427 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 14.55 | mm | 0.0582 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 10.67 | mm | 0.0427 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
