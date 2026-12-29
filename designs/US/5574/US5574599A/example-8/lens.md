# Zoom lens, 8 elements, 39.14 to 104.74 mm, f/4.1 to 8.26

- lens: US5574599A/example-8
- source: US5574599A
- example: Example 8, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.14 to 104.74
- f_number: 4.1 to 8.26
- half_field_deg: 28.95 to 11.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and zooming method". It has 8
elements with spherical surfaces only. The focal length is 39.14 to 104.74 mm at f/4.1 to 8.26, with
a half field of 28.95 to 11.65 degrees. The table gives 3 positions.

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
| 1 | 39.14 | 4.1 | 28.95 | 21.04 | 13.83 | 18.859657 |
| 2 | 49.97 | not given | not given | 13.81 | 12.54 | 26.376879 |
| 3 | 104.74 | 8.26 | 11.65 | 0.79 | 7.13 | 67.09312 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -171.489 | 1.3 | 1.7859 / 44.2 | element 1 |
| 2 | 20.726 | 2.71 | air |  |
| 3 | 24.59 | 3.2 | 1.80518 / 25.4 | element 2 |
| 4 | 68.864 | d4 | air |  |
| 5 | 46.91 | 2.7 | 1.48749 / 70.2 | element 3 |
| 6 | -47.708 | 0.15 | air |  |
| 7 | 16.847 | 5.27 | 1.51633 / 64.2 | element 4 |
| 8 | 74.377 | 0.78 | air |  |
| 9 | -62.237 | 5.19 | 1.84666 / 23.9 | element 5 |
| 10 | 19.121 | 0.46 | air |  |
| 11 | 31.255 | 3.2 | 1.68893 / 31.1 | element 6 |
| 12 | -31.255 | d12 | air |  |
| 13 | -34.517 | 2.5 | 1.74077 / 27.8 | element 7 |
| 14 | -21.169 | 5.31 | air |  |
| 15 | -16.837 | 1.25 | 1.713 / 53.8 | element 8 |
| 16 | -73.193 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.14 | mm | 0.157 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 49.97 | mm | 0.2 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 104.74 | mm | 0.419 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
