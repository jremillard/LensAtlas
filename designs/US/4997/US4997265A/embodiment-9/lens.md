# Reproduction lens, 6 elements, 168.51 mm, f/6

- lens: US4997265A/embodiment-9
- source: US4997265A
- example: Embodiment 9, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 168.51
- f_number: 6
- half_field_deg: 16.4
- magnification: -2 to -0.5
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Zoom lens for variable power copying
apparatus". It has 6 elements with spherical surfaces only. The focal length is 168.51 mm at f/6,
with a half field of 16.4 degrees. It is used at a magnification of -2 to -0.5. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d2 | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 168.51 | 6 | 16.4 | 227.6746 | -2 | 4.413 | 7.514 | 8.922 | 3.005 | 486.0531 |
| 2 | 190.02 | 6.5 | 21.3 | 356.8652 | -1 | 1.315 | 10.612 | 10.612 | 1.315 | 356.8652 |
| 3 | 168.51 | 6 | 16.4 | 486.0531 | -0.5 | 3.005 | 8.922 | 7.514 | 4.413 | 227.6746 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -58.714 | 3.417 | 1.70154 / 41.1 | element 1 |
| 2 | -338.595 | d2 | air |  |
| 3 | 321.739 | 10.328 | 1.6935 / 53.3 | element 2 |
| 4 | -59.491 | d4 | air |  |
| 5 | -41.37 | 9.117 | 1.7552 / 27.5 | element 3 |
| 6 | -51.481 | 0.558 | air |  |
| 7 | infinity | 0.558 | air | stop |
| 8 | 51.481 | 9.117 | 1.7552 / 27.5 | element 4 |
| 9 | 41.37 | d9 | air |  |
| 10 | 59.491 | 10.328 | 1.6935 / 53.3 | element 5 |
| 11 | -321.739 | d11 | air |  |
| 12 | 338.595 | 3.417 | 1.70154 / 41.1 | element 6 |
| 13 | 58.714 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 168.51 | mm | 0.674 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 190.02 | mm | 0.76 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 168.51 | mm | 0.674 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnifications 2, 1, 0.5 without a sign and no object distance. The object
  distances and the last thickness are calculated from them.
