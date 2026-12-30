# Zoom lens, 14 elements, 100 to 300 mm, f/5.6

- lens: US4420226A/example-5
- source: US4420226A
- example: Example 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 300
- f_number: 5.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of short total length". It has 14
elements with spherical surfaces only. The focal length is 100 to 300 mm at f/5.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 5.6 | not given | 5.4233 | 38.7633 | 27.2117 | 82.107175 |
| 2 | 200 | 5.6 | not given | 47.4233 | 19.7157 | 4.2593 | 82.107145 |
| 3 | 300 | 5.6 | not given | 61.4233 | 0.6681 | 9.3069 | 82.107118 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.38353 | 3 | 1.80518 / 25.4 | element 1 |
| 2 | 79.09396 | 7 | 1.58913 / 61.1 | element 2 |
| 3 | 1630.32675 | 0.2 | air |  |
| 4 | 110.2491 | 5 | 1.51633 / 64.1 | element 3 |
| 5 | 116312 | d5 | air |  |
| 6 | -428.7785 | 1.5 | 1.6968 / 55.5 | element 4 |
| 7 | 51.9271 | 3.33372 | air |  |
| 8 | -60.71653 | 1.5 | 1.6968 / 55.5 | element 5 |
| 9 | 45.23708 | 3.59112 | 1.80518 / 25.4 | element 6 |
| 10 | 2035.53924 | d10 | air |  |
| 11 | 117.04914 | 5.46909 | 1.53172 / 48.9 | element 7 |
| 12 | -34.67804 | 2.4 | 1.80518 / 25.4 | element 8 |
| 13 | -63.11608 | d13 | air |  |
| 14 | 36.80057 | 4 | 1.61375 / 56.4 | element 9 |
| 15 | 106.71529 | 1 | air |  |
| 16 | 65.7732 | 2.5 | 1.84666 / 23.9 | element 10 |
| 17 | 36.82575 | 3.95989 | 1.5927 / 35.3 | element 11 |
| 18 | 63.63947 | 33.85736 | air |  |
| 19 | 137.6326 | 3.5 | 1.60311 / 60.7 | element 12 |
| 20 | -108.04972 | 2.51287 | air |  |
| 21 | -30.19297 | 1.5 | 1.7725 / 49.6 | element 13 |
| 22 | 273.98035 | 3.85319 | 1.64769 / 33.8 | element 14 |
| 23 | -65.66392 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 300 | mm | 1.2 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- r5 is printed as 1.16312D+05, which is 116312.
