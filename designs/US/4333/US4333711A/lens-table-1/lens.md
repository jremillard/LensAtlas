# Reproduction lens, 8 elements, 247.2 to 255 mm, f/5.6

- lens: US4333711A/lens-table-1
- source: US4333711A
- example: Lens table 1, in text.md
- type: reproduction lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 247.2 to 255
- f_number: 5.6
- half_field_deg: 14.17 to 16.26
- wavelength_um: 0.5876
- reading: program
- magnification: -0.707 to -1

## Description

A reproduction lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens for copying".
It has 8 elements with spherical surfaces only. The focal length is 247.2 to 255 mm at f/5.6, with a
half field of 14.17 to 16.26 degrees, at a magnification of -0.707 to -1. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 4.98 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d4 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 247.2 | 5.6 | 14.17 | 504.108864 | -0.7071 | 38.06 | 373.517466 |
| 2 | 255 | 5.6 | 16.26 | 455.704858 | -1 | 5 | 455.007437 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.943 | 5 | 1.51633 / 64.1 | element 1 |
| 2 | 54.662 | 6.09 | air |  |
| 3 | 54.954 | 9.99 | 1.51112 / 60.5 | element 2 |
| 4 | 81.487 | d4 | air |  |
| 5 | 53.339 | 9.01 | 1.6935 / 53.2 | element 3 |
| 6 | 167.595 | 12.42 | 1.61293 / 37 | element 4 |
| 7 | 41.833 | 7.1 | air |  |
| 8 | 65.07 | 4.5 | 1.60311 / 60.7 | element 5 |
| 9 | 110.597 | 19.91 | air |  |
| 10 | -149.268 | 5 | 1.60311 / 60.7 | element 6 |
| 11 | -76.765 | 5.74 | air |  |
| 12 | -43.201 | 12.51 | 1.57309 / 42.6 | element 7 |
| 13 | -107.943 | 9.07 | 1.6779 / 55.3 | element 8 |
| 14 | -60.832 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 247.2 | mm | 0.989 | printed | lens table of Lens table 1 in text.md |
| m_1 | magnification, absolute value, object at the given distance | position 1 | 0.7071 |  | 0.00707 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 255 | mm | 1.02 | printed | lens table of Lens table 1 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 1 |  | 0.5 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent prints that it is 0.393 times the shortest focal length behind surface 1 at the
  first position. The distance from surface 9 follows from that.
- The patent does not print the object distances. They were calculated from the magnifications,
  -1/√2 and -1. The distance from object to image is then the same at both positions, as the text
  says.
