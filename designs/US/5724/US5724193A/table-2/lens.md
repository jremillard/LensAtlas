# Zoom lens, 8 elements, 16.78 to 27 mm, f/3.6 to 4.7

- lens: US5724193A/table-2
- source: US5724193A
- example: Table 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.78 to 27
- f_number: 3.6 to 4.7
- half_field_deg: 85 to 46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Super wide angle zoom lens". It
has 8 elements with spherical surfaces only. The focal length is 16.78 to 27 mm at f/3.6 to 4.7,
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

| position | focal length | F-number | half field (deg) | d6 | d17 |
|---|---|---|---|---|---|
| 1 | 16.78 | 3.6 | 85 | 17.53 | 40.50367 |
| 2 | 20.64 | 4 | 62 | 10.97 | 45.552751 |
| 3 | 27 | 4.7 | 46 | 4.23 | 53.895548 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.067 | 1.5 | 1.7725 / 49.6 | element 1 |
| 2 | 13.724 | 9.16 | air |  |
| 3 | -76.652 | 1.5 | 1.804 / 46.6 | element 2 |
| 4 | 28.591 | 0.1 | air |  |
| 5 | 22.385 | 10.2 | 1.71736 / 29.5 | element 3 |
| 6 | -112.571 | d6 | air |  |
| 7 | infinity | 1.2 | air | stop |
| 8 | 87.421 | 2.19 | 1.64769 / 33.8 | element 4 |
| 9 | -51.177 | 0.1 | air |  |
| 10 | 18.89 | 3.24 | 1.48749 / 70.2 | element 5 |
| 11 | -42.356 | 0.55 | air |  |
| 12 | -24.801 | 6.75 | 1.834 / 37.2 | element 6 |
| 13 | -38.928 | 0.2 | air |  |
| 14 | -518.306 | 1.5 | 1.80518 / 25.4 | element 7 |
| 15 | 21.727 | 1.42 | air |  |
| 16 | 165.986 | 2.77 | 1.6516 / 58.5 | element 8 |
| 17 | -24.258 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.78 | mm | 0.0671 | printed | lens table of Table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.49 | mm | 0.162 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 20.64 | mm | 0.0826 | printed | lens table of Table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.54 | mm | 0.182 | printed | lens table of Table 2 in text.md |
| f_3 | focal length | position 3 | 27 | mm | 0.108 | printed | lens table of Table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.89 | mm | 0.216 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the diaphragm moves together with the rear group. The patent prints the place of the
  paraxial entrance pupil at the wide end (ENP(P)). It puts the stop 1.2 mm in front of the first
  surface of the rear group.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
