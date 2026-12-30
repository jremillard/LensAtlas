# Zoom lens, 10 elements, 28.8 to 67.2 mm, f/3.83 to 6.97

- lens: US5737129A/embodiment-4
- source: US5737129A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 67.2
- f_number: 3.83 to 6.97
- half_field_deg: 37.48 to 17.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 28.8 to 67.2 mm at f/3.83 to 6.97, with a half field of
37.48 to 17.46 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d20 |
|---|---|---|---|---|---|
| 1 | 28.8 | 3.83 | 37.485 | 20.9642 | 19.281893 |
| 2 | 46.82 | 5.3 | 24.26 | 8.1413 | 30.371463 |
| 3 | 67.2 | 6.97 | 17.46 | 1.92 | 42.922315 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.7484 | 1.408 | 1.79668 / 45.37 | element 1 |
| 2 | 21.3921 | 2.816 | air |  |
| 3 | 42.9528 | 1.28 | 1.84042 / 43.35 | element 2 |
| 4 | 19.0318 | 2.944 | air |  |
| 5 | 20.3672 | 3.84 | 1.7552 / 27.61 | element 3 |
| 6 | 41.8325 | d6 | air |  |
| 7 | 20.2612 | 2.816 | 1.62041 / 60.14 | element 4 |
| 8 | 232.5769 | 1.92 | air |  |
| 9 | 14.6217 | 3.456 | 1.53996 / 59.6 | element 5 |
| 10 | -26.3263 | 1.024 | 1.86074 / 23.01 | element 6 |
| 11 | -132.1234 | 0.64 | air |  |
| 12 | -49.4641 | 2.56 | 1.84042 / 43.35 | element 7 |
| 13 | 15.3902 | 0.64 | air |  |
| 14 | 22.5125 | 2.56 | 1.66755 / 41.96 | element 8 |
| 15 | -23.0999 | 0.64 | air |  |
| 16 | infinity | 4.48 | air | stop |
| 17 | -16.3562 | 2.304 | 1.79631 / 40.9 | element 9 |
| 18 | -14.0394 | 4.48 | air |  |
| 19 | -9.9751 | 1.536 | 1.6968 / 55.6 | element 10 |
| 20 | -25.4471 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.2821 | mm | 0.0771 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 46.82 | mm | 0.187 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.3719 | mm | 0.121 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 67.2 | mm | 0.269 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.923 | mm | 0.172 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
