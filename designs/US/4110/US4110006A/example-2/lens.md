# Zoom lens, 19 elements, 150 to 600 mm, f/5.6

- lens: US4110006A/example-2
- source: US4110006A
- example: Example 2 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 150 to 600
- f_number: 5.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Telephoto type zoom lens". It has 19 elements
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

| position | focal length | d14 | d19 | d24 | d34 |
|---|---|---|---|---|---|
| 1 | 150 | 1.025 | 41.72 | 114.796 | 122.2175 |
| 2 | 300 | 99.236 | 29.416 | 28.889 | 122.2234 |
| 3 | 600 | 149.045 | 4.938 | 3.558 | 122.2298 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 342.83 | 8.21 | 1.48749 / 70.1 | element 1 |
| 2 | -659.02 | 0.2 | air |  |
| 3 | 142.563 | 8.19 | 1.497 / 81.3 | element 2 |
| 4 | 379.93 | 30.86 | air |  |
| 5 | 1244.89 | 3.5 | 1.7859 / 44.1 | element 3 |
| 6 | 221.79 | 6.31 | air |  |
| 7 | 506.57 | 3.5 | 1.7859 / 44.1 | element 4 |
| 8 | 184.013 | 38.52 | air |  |
| 9 | 328.07 | 6.86 | 1.497 / 81.3 | element 5 |
| 10 | -475.08 | 0.2 | air |  |
| 11 | 160.086 | 6.15 | 1.497 / 81.3 | element 6 |
| 12 | 541.485 | 2 | air |  |
| 13 | 514.7 | 3 | 1.5163 / 64.1 | element 7 |
| 14 | 281.96 | d14 | air |  |
| 15 | -827.66 | 1.5 | 1.6425 / 58.4 | element 8 |
| 16 | 60.371 | 8.09 | air |  |
| 17 | -65.481 | 1.5 | 1.6425 / 58.4 | element 9 |
| 18 | 64.303 | 4.28 | 1.8051 / 25.4 | element 10 |
| 19 | 1404.9 | d19 | air |  |
| 20 | 527.33 | 4.61 | 1.6031 / 60.7 | element 11 |
| 21 | -77.35 | 0.2 | air |  |
| 22 | 126.845 | 5.33 | 1.48749 / 70.1 | element 12 |
| 23 | -81.459 | 1.5 | 1.834 / 37.2 | element 13 |
| 24 | -5600 | d24 | air |  |
| 25 | 160.766 | 4 | 1.48749 / 70.1 | element 14 |
| 26 | -326.67 | 1 | air |  |
| 27 | 49.852 | 6.51 | 1.497 / 81.3 | element 15 |
| 28 | -250.05 | 2 | 1.59551 / 39.2 | element 16 |
| 29 | 75.885 | 43.03 | air |  |
| 30 | -225.6 | 1.5 | 1.53375 / 55.5 | element 17 |
| 31 | 93.124 | 1.84 | air |  |
| 32 | 176.451 | 1.5 | 1.79952 / 42.2 | element 18 |
| 33 | 36.268 | 4.78 | 1.62004 / 36.3 | element 19 |
| 34 | -117.14 | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 150 | mm | 0.6 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 300 | mm | 1.2 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 600 | mm | 2.4 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths 150, 300 and 600 are nominal: the calculated ones are up to 1.4 % away,
  while the image distance stays the same at all three positions to 0.01 mm.
- Radius R21 is printed as +77.35. Used: -77.35, as in example 6 with the same rear part; only then
  the lens forms an image.
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Doubtful values** `f_1`, `f_3` (calculated 151.682 and 595.083): the reason is given in the
  notes above.
