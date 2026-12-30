# Zoom lens, 9 elements, 6.23 to 11.84 mm, f/3.91 to 3.99

- lens: US7106521B2/embodiment-2
- source: US7106521B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.23 to 11.84
- f_number: 3.91 to 3.99
- half_field_deg: 28.05 to 15.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera with the zoom lens". It
has 9 elements with spherical surfaces only. The focal length is 6.23 to 11.84 mm at f/3.91 to 3.99,
with a half field of 28.05 to 15.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.23 | 3.91 | 28.05 | 0.49 | 6.89 | 2 | 5.84 | 0.700568 |
| 2 | 8.46 | not given | not given | 3.33 | 4.04 | 1.58 | 6.26 | 0.701458 |
| 3 | 11.84 | 3.99 | 15.65 | 6.17 | 1.2 | 1.26 | 6.58 | 0.700326 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.316 | 0.7 | 1.84666 / 23.9 | element 1 |
| 2 | 11.335 | 2.77 | 1.804 / 46.6 | element 2 |
| 3 | 74.097 | d3 | air |  |
| 4 | 23.053 | 0.5 | 1.834 / 37.2 | element 3 |
| 5 | 4.849 | 2.16 | air |  |
| 6 | -11.431 | 0.5 | 1.48749 / 70.2 | element 4 |
| 7 | 6.428 | 1.88 | 1.84666 / 23.9 | element 5 |
| 8 | 114.773 | d8 | air |  |
| 9 | infinity | 0.7 | air | stop |
| 10 | 4.99 | 1.91 | 1.70154 / 41.2 | element 6 |
| 11 | -3.997 | 1.87 | 1.84666 / 23.9 | element 7 |
| 12 | 5.633 | 0.2 | air |  |
| 13 | 18.477 | 1.01 | 1.84666 / 23.9 | element 8 |
| 14 | -16.287 | d14 | air |  |
| 15 | 25.923 | 1.26 | 1.883 / 40.8 | element 9 |
| 16 | -15.415 | d16 | air |  |
| 17 | infinity | 2.21 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.23 | mm | 0.0249 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 8.46 | mm | 0.0338 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 11.84 | mm | 0.0474 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
