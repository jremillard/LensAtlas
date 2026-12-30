# Zoom lens, 8 elements, 36.04 to 101.81 mm, f/3.95 to 8.26

- lens: US5574599A/example-7
- source: US5574599A
- example: Example 7, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.04 to 101.81
- f_number: 3.95 to 8.26
- half_field_deg: 31 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and zooming method". It has 8
elements with spherical surfaces only. The focal length is 36.04 to 101.81 mm at f/3.95 to 8.26,
with a half field of 31 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 36.04 | 3.95 | 31 | 23.2 | 13.23 | 15.12579 |
| 2 | 54.55 | not given | not given | 12.2 | 9.92 | 28.561243 |
| 3 | 101.81 | 8.26 | 12 | 1.2 | 6.92 | 59.011531 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -118.409 | 1.3 | 1.8061 / 41 | element 1 |
| 2 | 22.211 | 2.19 | air |  |
| 3 | 24.158 | 4 | 1.74077 / 27.8 | element 2 |
| 4 | 87.982 | d4 | air |  |
| 5 | 34.227 | 3 | 1.51633 / 64.2 | element 3 |
| 6 | -59.768 | 1.7 | air |  |
| 7 | 17.949 | 4 | 1.51742 / 52.4 | element 4 |
| 8 | -501.981 | 1.41 | air |  |
| 9 | -43.4 | 5 | 1.84666 / 23.9 | element 5 |
| 10 | 28.338 | 0.62 | air |  |
| 11 | 173.359 | 3 | 1.69895 / 30.1 | element 6 |
| 12 | -32.551 | d12 | air |  |
| 13 | 771.944 | 3.5 | 1.68893 / 31.1 | element 7 |
| 14 | -35.79 | 4.39 | air |  |
| 15 | -15.346 | 1.4 | 1.713 / 53.8 | element 8 |
| 16 | -138.628 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.04 | mm | 0.144 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 54.55 | mm | 0.218 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 101.81 | mm | 0.407 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
