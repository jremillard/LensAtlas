# Zoom lens, 10 elements, 100 to 195 mm, f/5.6

- lens: US4168110A/example-3
- source: US4168110A
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 195
- f_number: 5.6
- half_field_deg: 24 to 12.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens having small
distortion". It has 10 elements with spherical surfaces only. The focal length is 100 to 195 mm at
f/5.6, with a half field of 24 to 12.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 5.86 behind surface 14, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d20 |
|---|---|---|---|---|---|
| 1 | 100 | 5.6 | 24 | 68.39 | 88.276766 |
| 2 | 150 | 5.6 | not given | 21.77 | 116.91546 |
| 3 | 195 | 5.6 | 12.6 | 0.25 | 142.686337 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 247.982 | 3.61 | 1.834 / 37.2 | element 1 |
| 2 | 56.899 | 10.72 | air |  |
| 3 | -4553.575 | 2.93 | 1.804 / 46.6 | element 2 |
| 4 | 264.703 | 3.7 | air |  |
| 5 | 82.2 | 6.44 | 1.80518 / 25.4 | element 3 |
| 6 | 302.284 | d6 | air |  |
| 7 | 67.126 | 5.37 | 1.64 / 60.1 | element 4 |
| 8 | 255.744 | 0.12 | air |  |
| 9 | 54.277 | 4.88 | 1.72916 / 54.7 | element 5 |
| 10 | 120.758 | 0.12 | air |  |
| 11 | 44.629 | 4.39 | 1.51821 / 65 | element 6 |
| 12 | 75.505 | 6.73 | air |  |
| 13 | 238.778 | 8.98 | 1.80518 / 25.4 | element 7 |
| 14 | 30.186 | 12.67 | air |  |
| 15 | 63.005 | 9.91 | 1.6223 / 53.2 | element 8 |
| 16 | -130.347 | 1.64 | air |  |
| 17 | 94.915 | 4.31 | 1.5927 / 35.3 | element 9 |
| 18 | -55.2 | 1.47 | air |  |
| 19 | -52.075 | 1.9 | 1.804 / 46.6 | element 10 |
| 20 | 82.384 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- A second, fixed diaphragm behind the last surface that moves with the zoom.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
