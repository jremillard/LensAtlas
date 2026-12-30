# Zoom lens, 18 elements, 150 to 600 mm, f/5.6

- lens: US4110006A/example-3
- source: US4110006A
- example: Example 3 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 150 to 600
- f_number: 5.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Telephoto type zoom lens". It has 18 elements
with spherical surfaces only. The focal length is 150 to 600 mm at f/5.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d14 | d19 | d24 | d32 |
|---|---|---|---|---|---|
| 1 | 150 | 0.613 | 42.983 | 114.768 | 123.4562 |
| 2 | 300 | 98.824 | 30.679 | 28.861 | 123.4571 |
| 3 | 600 | 148.633 | 6.201 | 3.53 | 123.4538 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 406.814 | 9 | 1.48749 / 70.1 | element 1 |
| 2 | -551.407 | 0.2 | air |  |
| 3 | 143.477 | 7.7 | 1.497 / 81.3 | element 2 |
| 4 | 411.038 | 31.3 | air |  |
| 5 | 1242.6 | 3.5 | 1.7859 / 44.1 | element 3 |
| 6 | 218.21 | 6.02 | air |  |
| 7 | 415.61 | 3.5 | 1.7859 / 44.1 | element 4 |
| 8 | 182.256 | 37.2 | air |  |
| 9 | 337.9 | 5.8 | 1.497 / 81.3 | element 5 |
| 10 | -584.48 | 0.2 | air |  |
| 11 | 152.625 | 5.5 | 1.497 / 81.3 | element 6 |
| 12 | 509.52 | 2 | air |  |
| 13 | 540.33 | 3 | 1.60311 / 60.7 | element 7 |
| 14 | 301.78 | d14 | air |  |
| 15 | -928.402 | 1.5 | 1.6968 / 55.5 | element 8 |
| 16 | 67.2 | 6.48 | air |  |
| 17 | -68.245 | 1.5 | 1.6968 / 55.5 | element 9 |
| 18 | 64.844 | 3.58 | 1.80518 / 25.4 | element 10 |
| 19 | -3589 | d19 | air |  |
| 20 | 705.266 | 3.83 | 1.60311 / 60.7 | element 11 |
| 21 | -76.8 | 0.2 | air |  |
| 22 | 131.558 | 4.53 | 1.48749 / 70.1 | element 12 |
| 23 | -84.424 | 1.5 | 1.834 / 37.2 | element 13 |
| 24 | -2030 | d24 | air |  |
| 25 | 199.89 | 4 | 1.60311 / 60.7 | element 14 |
| 26 | -377.69 | 0.42 | air |  |
| 27 | 49.759 | 5.72 | 1.497 / 81.3 | element 15 |
| 28 | -236.28 | 2 | 1.59551 / 39.2 | element 16 |
| 29 | 74.642 | 47.99 | air |  |
| 30 | -85.727 | 1.5 | 1.804 / 46.6 | element 17 |
| 31 | 41.137 | 8.23 | 1.59551 / 39.2 | element 18 |
| 32 | -53.983 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 150 | mm | 0.6 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 300 | mm | 1.2 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 600 | mm | 2.4 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths 150, 300 and 600 are nominal: the calculated ones are up to 1.4 % away,
  while the image distance stays the same at all three positions to 0.01 mm.
- The sign of radius R32 is damaged in the text (".upsilon.53.983"). Used: -53.983.
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Doubtful values** `f_1`, `f_3` (calculated 151.691 and 595.057): the reason is given in the
  notes above.
