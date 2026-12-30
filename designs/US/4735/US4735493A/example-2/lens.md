# Zoom lens, 10 elements, 100 to 172.4 mm, f/4.6 to 5.7

- lens: US4735493A/example-2
- source: US4735493A
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 172.4
- f_number: 4.6 to 5.7
- half_field_deg: 38.2 to 24.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wipe-angle zoom lens system". It
has 10 elements with spherical surfaces only. The focal length is 100 to 172.4 mm at f/4.6 to 5.7,
with a half field of 38.2 to 24.3 degrees. The table gives 3 positions.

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
| 1 | 100 | 4.6 | 38.2 | 52.949 | 35.086 | 140.89591 |
| 2 | 133.3 | not given | not given | 23.793 | 20.404 | 172.514745 |
| 3 | 172.4 | 5.7 | 24.3 | 4.985 | 12.23 | 208.00455 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 386.686 | 9.65 | 1.72 / 50.2 | element 1 |
| 2 | 3321.006 | 0.36 | air |  |
| 3 | 296.696 | 4.8 | 1.7432 / 49.3 | element 2 |
| 4 | 59.314 | 23.44 | air |  |
| 5 | -861.315 | 4.44 | 1.7859 / 44.2 | element 3 |
| 6 | 97.125 | 6.93 | air |  |
| 7 | 92.233 | 15.07 | 1.80518 / 25.4 | element 4 |
| 8 | 639.289 | d8 | air |  |
| 9 | 249.653 | 17.77 | 1.6968 / 55.5 | element 5 |
| 10 | -77.316 | 4.82 | 1.80518 / 25.4 | element 6 |
| 11 | -220.196 | d11 | air |  |
| 12 | 65.586 | 23.1 | 1.757 / 47.9 | element 7 |
| 13 | infinity | 6.58 | air | stop |
| 14 | -123.679 | 3.55 | 1.61117 / 55.9 | element 8 |
| 15 | 68.257 | 2.61 | air |  |
| 16 | 235.15 | 4.11 | 1.834 / 37.2 | element 9 |
| 17 | 51.835 | 12.07 | 1.51633 / 64.1 | element 10 |
| 18 | -65.742 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 133.3 | mm | 0.533 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 172.4 | mm | 0.69 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is usually within or just in front of the rear group and
  moves with it. Surface 13 is there.
