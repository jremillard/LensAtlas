# Zoom lens, 10 elements, 100 to 172.3 mm, f/3.6 to 4.6

- lens: US4735493A/example-7
- source: US4735493A
- example: Example 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 172.3
- f_number: 3.6 to 4.6
- half_field_deg: 37.1 to 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wipe-angle zoom lens system". It
has 10 elements with spherical surfaces only. The focal length is 100 to 172.3 mm at f/3.6 to 4.6,
with a half field of 37.1 to 23.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d11 | d18 |
|---|---|---|---|---|---|---|
| 1 | 100 | 3.6 | 37.1 | 62.505 | 30.717 | 137.911546 |
| 2 | 132 | not given | not given | 30.971 | 16.61 | 168.054758 |
| 3 | 172.3 | 4.6 | 23.5 | 9.146 | 8.722 | 204.002272 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 391.799 | 10.11 | 1.72 / 50.2 | element 1 |
| 2 | 2847.097 | 0.35 | air |  |
| 3 | 293.242 | 4.8 | 1.7432 / 49.3 | element 2 |
| 4 | 62.658 | 27.42 | air |  |
| 5 | -921.594 | 4.45 | 1.7859 / 44.2 | element 3 |
| 6 | 98.022 | 5.7 | air |  |
| 7 | 93.31 | 17.34 | 1.80518 / 25.4 | element 4 |
| 8 | 672.809 | d8 | air |  |
| 9 | 236.97 | 13.8 | 1.6968 / 55.5 | element 5 |
| 10 | -79.174 | 4.83 | 1.80518 / 25.4 | element 6 |
| 11 | -228.707 | d11 | air |  |
| 12 | 70.678 | 30.23 | 1.757 / 47.9 | element 7 |
| 13 | infinity | 4.31 | air | stop |
| 14 | -142.441 | 3.54 | 1.6223 / 53.2 | element 8 |
| 15 | 65.421 | 3.65 | air |  |
| 16 | 214.797 | 4.1 | 1.834 / 37.2 | element 9 |
| 17 | 58.808 | 14.87 | 1.51633 / 64.1 | element 10 |
| 18 | -71.314 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 132 | mm | 0.528 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 172.3 | mm | 0.689 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is usually within or just in front of the rear group and
  moves with it. Surface 13 is there.
