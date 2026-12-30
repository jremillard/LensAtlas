# Zoom lens, 11 elements, 100 to 198 mm, f/3.5

- lens: US4329022A/example-5
- source: US4329022A
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 198
- f_number: 3.5
- half_field_deg: 42 to 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Two group type zoom lens with wide image
angle". It has 11 elements with spherical surfaces only. The focal length is 100 to 198 mm at f/3.5,
with a half field of 42 to 23.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d22 |
|---|---|---|---|---|---|
| 1 | 100 | 3.5 | 42 | 143.84 | 130.796491 |
| 2 | 140 | 3.5 | not given | 61.03 | 162.647788 |
| 3 | 198 | 3.5 | 23.5 | 3.51 | 206.360267 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 711.279 | 22.07 | 1.6668 / 33 | element 1 |
| 2 | -3737.096 | 0.44 | air |  |
| 3 | 794.133 | 9.93 | 1.72342 / 38 | element 2 |
| 4 | 114.294 | 42.89 | air |  |
| 5 | 1230.661 | 17.26 | 1.60323 / 42.3 | element 3 |
| 6 | -366.423 | 1.29 | air |  |
| 7 | -1178.951 | 7.78 | 1.7725 / 49.6 | element 4 |
| 8 | 131.815 | 32.26 | air |  |
| 9 | 154.446 | 22.66 | 1.6727 / 32.1 | element 5 |
| 10 | 448.812 | d10 | air |  |
| 11 | 212.245 | 8.19 | 1.51633 / 64.1 | element 6 |
| 12 | -5424.395 | 0.4 | air |  |
| 13 | 113.742 | 27.18 | 1.51633 / 64.1 | element 7 |
| 14 | 879.355 | 0.43 | air |  |
| 15 | 95.464 | 15.08 | 1.51633 / 64.1 | element 8 |
| 16 | 798.145 | 13.37 | air |  |
| 17 | -426.774 | 21.9 | 1.71736 / 29.5 | element 9 |
| 18 | 64.919 | 13.79 | air |  |
| 19 | -820.318 | 8.63 | 1.62041 / 60.3 | element 10 |
| 20 | -143.238 | 0.43 | air |  |
| 21 | 163.177 | 8.63 | 1.62374 / 47.1 | element 11 |
| 22 | 437.844 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 140 | mm | 0.56 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 198 | mm | 0.792 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 141.111). The
  patent means something else, or the number was misread.
