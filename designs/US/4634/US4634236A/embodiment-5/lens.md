# Zoom lens, 10 elements, 28.8 to 82.5 mm, f/3.6 to 4.6

- lens: US4634236A/embodiment-5
- source: US4634236A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82.5
- f_number: 3.6 to 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system of a
relatively high zoom ratio capable of providing a wide field angle". It has 10 elements with
spherical surfaces only. The focal length is 28.8 to 82.5 mm at f/3.6 to 4.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.75 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.6 | not given | 0.7 | 25.841 | 2.8 | 37.649499 |
| 2 | 40 | 4.1 | not given | 8.668 | 16.373 | 11.363 | 37.649243 |
| 3 | 82.5 | 4.6 | not given | 28.341 | 1.2 | 34 | 37.647997 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.268 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 56.851 | 6.3 | 1.816 / 46.6 | element 2 |
| 3 | 7199.94 | d3 | air |  |
| 4 | 104.813 | 1.2 | 1.863 / 41.5 | element 3 |
| 5 | 16.825 | 7.2 | air |  |
| 6 | -89.707 | 1.4 | 1.618 / 63.4 | element 4 |
| 7 | 61.672 | 0.1 | air |  |
| 8 | 28.752 | 3.8 | 1.76182 / 26.6 | element 5 |
| 9 | 261.922 | d9 | air |  |
| 10 | 26.962 | 3 | 1.757 / 47.73 | element 6 |
| 11 | 262.764 | 3.5 | air |  |
| 12 | 19.367 | 3 | 1.6968 / 55.52 | element 7 |
| 13 | 52.037 | 1.5 | air |  |
| 14 | -118.613 | 3 | 1.84666 / 23.9 | element 8 |
| 15 | 17.328 | 2 | air |  |
| 16 | 83.571 | 2.5 | 1.62588 / 35.7 | element 9 |
| 17 | -29.69 | d17 | air |  |
| 18 | 51.277 | 2.5 | 1.62588 / 35.7 | element 10 |
| 19 | 92.269 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.5 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- A second stop with a fixed opening moves between the third and the fourth group. It stands -0.2,
  1.863 and 9.0 behind surface 17 in the three positions. The space d17 is the sum of the two
  printed parts.
