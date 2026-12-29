# Zoom lens, 15 elements, 100 to 400 mm, f/5.6

- lens: US5448412A/example-4
- source: US5448412A
- example: Example 4, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 100 to 400
- f_number: 5.6
- half_field_deg: 12.5 to 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto zoom lens system". It
has 15 elements with spherical surfaces only. The focal length is 100 to 400 mm at f/5.6, with a
half field of 12.5 to 3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d14 | d17 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 5.6 | 12.5 | 2.23 | 50.85 | 19.51 | 74.827379 |
| 2 | 400 | 5.6 | 3 | 47.88 | 3.05 | 21.66 | 74.856035 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.622 | 6.8 | 1.48749 / 70.2 | element 1 |
| 2 | 485.042 | 0.8 | air |  |
| 3 | 59.601 | 9.1 | 1.48749 / 70.2 | element 2 |
| 4 | 117.513 | 2.3 | air |  |
| 5 | 68.058 | 3.8 | 1.8061 / 33.3 | element 3 |
| 6 | 48.222 | 20.07 | air |  |
| 7 | 89.413 | 10.2 | 1.48749 / 70.2 | element 4 |
| 8 | -135.866 | 3.3 | 1.68893 / 31.1 | element 5 |
| 9 | -473.446 | d9 | air |  |
| 10 | -367.978 | 1.8 | 1.7725 / 49.6 | element 6 |
| 11 | 49.672 | 3.8 | air |  |
| 12 | -56.654 | 2 | 1.755 / 52.3 | element 7 |
| 13 | 34.364 | 4.3 | 1.84666 / 23.9 | element 8 |
| 14 | 317.867 | d14 | air |  |
| 15 | 105.947 | 5.8 | 1.48749 / 70.2 | element 9 |
| 16 | -35.577 | 2.2 | 1.8061 / 33.3 | element 10 |
| 17 | -58.808 | d17 | air |  |
| 18 | 44.742 | 4.7 | 1.48749 / 70.2 | element 11 |
| 19 | -231.236 | 2.2 | 1.76182 / 26.5 | element 12 |
| 20 | 672.066 | 46.08 | air |  |
| 21 | 71.116 | 3.3 | 1.56732 / 42.8 | element 13 |
| 22 | -452.605 | 2.86 | air |  |
| 23 | -40.754 | 1.9 | 1.7725 / 49.6 | element 14 |
| 24 | 51.699 | 4.9 | 1.57309 / 42.6 | element 15 |
| 25 | -74.09 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 74.83 | mm | 0.299 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 400 | mm | 1.6 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 74.83 | mm | 0.299 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
