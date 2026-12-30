# Zoom lens, 7 elements, 16.79 to 27 mm, f/3.6 to 4.6

- lens: US5724193A/table-3
- source: US5724193A
- example: Table 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.79 to 27
- f_number: 3.6 to 4.6
- half_field_deg: 85 to 46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Super wide angle zoom lens". It
has 7 elements with spherical surfaces only. The focal length is 16.79 to 27 mm at f/3.6 to 4.6,
with a half field of 85 to 46 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 |
|---|---|---|---|---|---|
| 1 | 16.79 | 3.6 | 85 | 13.91 | 41.253846 |
| 2 | 20.64 | 4 | 62 | 7.7 | 46.002666 |
| 3 | 27 | 4.6 | 46 | 1.31 | 53.838842 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.209 | 1.5 | 1.7725 / 49.6 | element 1 |
| 2 | 13.836 | 8.59 | air |  |
| 3 | -118.743 | 1.5 | 1.804 / 46.6 | element 2 |
| 4 | 24.504 | 0.1 | air |  |
| 5 | 20.267 | 12.19 | 1.7552 / 27.5 | element 3 |
| 6 | -297.354 | d6 | air |  |
| 7 | infinity | 1.2 | air | stop |
| 8 | 20.942 | 3.16 | 1.6968 / 55.5 | element 4 |
| 9 | -35.434 | 0.91 | air |  |
| 10 | -16.512 | 4.86 | 1.834 / 37.2 | element 5 |
| 11 | -24.991 | 0.41 | air |  |
| 12 | 106.058 | 1.5 | 1.80518 / 25.4 | element 6 |
| 13 | 20.581 | 1.26 | air |  |
| 14 | 67.502 | 3.5 | 1.60311 / 60.7 | element 7 |
| 15 | -22.784 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.79 | mm | 0.0672 | printed | lens table of Table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.26 | mm | 0.165 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 20.64 | mm | 0.0826 | printed | lens table of Table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.03 | mm | 0.184 | printed | lens table of Table 3 in text.md |
| f_3 | focal length | position 3 | 27 | mm | 0.108 | printed | lens table of Table 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.91 | mm | 0.216 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the diaphragm moves together with the rear group. The patent prints the place of the
  paraxial entrance pupil at the wide end (ENP(P)). It puts the stop 1.2 mm in front of the first
  surface of the rear group.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
