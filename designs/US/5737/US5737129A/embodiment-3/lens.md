# Zoom lens, 10 elements, 28.8 to 67.2 mm, f/4.05 to 6.95

- lens: US5737129A/embodiment-3
- source: US5737129A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 67.2
- f_number: 4.05 to 6.95
- half_field_deg: 38.75 to 17.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 28.8 to 67.2 mm at f/4.05 to 6.95, with a half field of
38.75 to 17.57 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d20 |
|---|---|---|---|---|---|
| 1 | 28.8 | 4.05 | 38.75 | 21.12 | 18.898819 |
| 2 | 46.52 | 5.4 | 24.71 | 8.32 | 30.623912 |
| 3 | 67.2 | 6.95 | 17.57 | 1.92 | 44.303767 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.2669 | 1.408 | 1.79668 / 45.37 | element 1 |
| 2 | 17.6485 | 3.84 | air |  |
| 3 | 60.8589 | 1.28 | 1.84042 / 43.35 | element 2 |
| 4 | 32.2218 | 1.92 | air |  |
| 5 | 23.5811 | 3.84 | 1.7552 / 27.61 | element 3 |
| 6 | 64.192 | d6 | air |  |
| 7 | 19.8011 | 2.816 | 1.62041 / 60.14 | element 4 |
| 8 | -435.6789 | 3.84 | air |  |
| 9 | infinity | 1.28 | air | stop |
| 10 | 14.9697 | 3.456 | 1.53996 / 59.6 | element 5 |
| 11 | -23.1114 | 1.024 | 1.86074 / 23.01 | element 6 |
| 12 | 1830.0156 | 0.64 | air |  |
| 13 | -40.4057 | 1.92 | 1.84042 / 43.35 | element 7 |
| 14 | 13.8199 | 0.64 | air |  |
| 15 | 17.2987 | 3.2 | 1.65128 / 38.18 | element 8 |
| 16 | -17.7363 | 5.76 | air |  |
| 17 | -9.9014 | 2.304 | 1.744 / 45 | element 9 |
| 18 | -9.8358 | 3.84 | air |  |
| 19 | -9.8645 | 1.536 | 1.7481 / 52.3 | element 10 |
| 20 | -21.6676 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.8985 | mm | 0.0756 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 46.52 | mm | 0.186 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.6232 | mm | 0.122 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 67.2 | mm | 0.269 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 44.3023 | mm | 0.177 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints the thickness 2.560 behind surface 7. With it the back focus is 0.13
  to 0.17 mm too long. With 2.816 the focal lengths and the back focus of all three positions and
  the printed focal lengths f2 and f2a of the groups all come out within 0.001 mm, so 2.816 is used.
- The printed thickness 2.560 behind surface 7 is probably a misprint of 2.816. With 2.816 the focal
  lengths, the back focus at all three positions and the printed focal lengths f2 and f2a of the
  groups all come out within 0.001 mm. The table keeps the printed 2.56.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.