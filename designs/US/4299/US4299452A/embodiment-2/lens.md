# Zoom lens, 8 elements, 100 to 191.7 mm, f/3.5

- lens: US4299452A/embodiment-2
- source: US4299452A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 191.7
- f_number: 3.5
- half_field_deg: 31 to 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having two movable lens groups". It
has 8 elements with spherical surfaces only. The focal length is 100 to 191.7 mm at f/3.5, with a
half field of 31 to 17.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 |
|---|---|---|---|---|---|
| 1 | 100 | 3.5 | 31 | 103.43 | 104.70904 |
| 2 | not given | 3.5 | not given | 33.33 | 133.332502 |
| 3 | 191.7 | 3.5 | 17.4 | 2.85 | 157.187179 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.566 | 5.56 | 1.65844 / 50.9 | element 1 |
| 2 | 62.8298 | 29.11 | air |  |
| 3 | -1473.732 | 3.61 | 1.63854 / 55.4 | element 2 |
| 4 | 171.7279 | 5.71 | air |  |
| 5 | 89.5863 | 10.56 | 1.68893 / 31.1 | element 3 |
| 6 | 141.3738 | d6 | air |  |
| 7 | 113.3528 | 7.5 | 1.65844 / 50.9 | element 4 |
| 8 | -1863.216 | 0.42 | air |  |
| 9 | 60.8953 | 9.17 | 1.60311 / 60.7 | element 5 |
| 10 | 185.7648 | 3.47 | air |  |
| 11 | infinity | 3.47 | air | stop |
| 12 | 86.7785 | 12.03 | 1.60311 / 60.7 | element 6 |
| 13 | 124.0226 | 2.92 | air |  |
| 14 | -1419.585 | 7.55 | 1.80518 / 25.4 | element 7 |
| 15 | 45.2119 | 15.67 | air |  |
| 16 | 144.819 | 7.5 | 1.63636 / 35.4 | element 8 |
| 17 | -144.127 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 191.7 | mm | 0.767 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it between R10 and R11, without a distance. The middle of the space is taken.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
