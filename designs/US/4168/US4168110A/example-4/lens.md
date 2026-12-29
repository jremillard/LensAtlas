# Zoom lens, 11 elements, 100 to 195 mm, f/5.6

- lens: US4168110A/example-4
- source: US4168110A
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 195
- f_number: 5.6
- half_field_deg: 24.1 to 12.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens having small
distortion". It has 11 elements with spherical surfaces only. The focal length is 100 to 195 mm at
f/5.6, with a half field of 24.1 to 12.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 5.85 behind surface 14, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d22 |
|---|---|---|---|---|---|
| 1 | 100 | 5.6 | 24.1 | 64.94 | 84.427644 |
| 2 | 150 | 5.6 | not given | 20.73 | 113.581866 |
| 3 | 195 | 5.6 | 12.6 | 0.33 | 139.812474 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 241.483 | 3.61 | 1.834 / 37.2 | element 1 |
| 2 | 56.89 | 10.71 | air |  |
| 3 | -3723.676 | 2.93 | 1.804 / 46.6 | element 2 |
| 4 | 227.643 | 4.53 | air |  |
| 5 | 84.819 | 6.44 | 1.80518 / 25.4 | element 3 |
| 6 | 364.197 | d6 | air |  |
| 7 | 67.367 | 5.37 | 1.64 / 60.1 | element 4 |
| 8 | 263.198 | 0.12 | air |  |
| 9 | 54.131 | 4.88 | 1.72916 / 54.7 | element 5 |
| 10 | 120.235 | 0.12 | air |  |
| 11 | 44.348 | 4.39 | 1.51821 / 65 | element 6 |
| 12 | 75.268 | 6.53 | air |  |
| 13 | 226.418 | 8.99 | 1.80518 / 25.4 | element 7 |
| 14 | 30.668 | 13.39 | air |  |
| 15 | 67.029 | 12.12 | 1.6223 / 53.2 | element 8 |
| 16 | -126.95 | 0.39 | air |  |
| 17 | 91.585 | 4.88 | 1.5927 / 35.3 | element 9 |
| 18 | -55.528 | 1.45 | air |  |
| 19 | -50.958 | 1.95 | 1.804 / 46.6 | element 10 |
| 20 | 49.208 | 0.78 | air |  |
| 21 | 48.151 | 3.51 | 1.6968 / 55.5 | element 11 |
| 22 | 85.963 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- A second, fixed diaphragm behind the last surface that moves with the zoom.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
