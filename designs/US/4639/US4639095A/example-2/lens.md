# Zoom lens, 10 elements, 77.85 to 192.34 mm, f/4.5

- lens: US4639095A/example-2
- source: US4639095A
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 77.85 to 192.34
- f_number: 4.5
- half_field_deg: 17.25 to 38.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Telephoto zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 77.85 to 192.34 mm at f/4.5, with a half field of 17.25
to 38.92 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d18 |
|---|---|---|---|---|---|---|
| 1 | 77.85 | 4.5 | 17.25 | 1.562 | 14.8 | 50.011696 |
| 2 | 139.43 | 4.5 | not given | 44.622 | 7.74 | 50.011766 |
| 3 | 192.34 | 4.5 | 38.925 | 59.598 | 1.674 | 50.007983 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.53 | 2.6 | 1.80518 / 25.4 | element 1 |
| 2 | 44.77 | 9.29 | 1.6393 / 44.9 | element 2 |
| 3 | -326.47 | d3 | air |  |
| 4 | -194.61 | 1.45 | 1.7725 / 49.6 | element 3 |
| 5 | 60.7 | 2.39 | air |  |
| 6 | -53.9 | 2.5 | 1.7725 / 49.6 | element 4 |
| 7 | 27.34 | 4.13 | 1.84666 / 23.9 | element 5 |
| 8 | 188.93 | d8 | air |  |
| 9 | 208.9 | 2.57 | 1.6935 / 53.2 | element 6 |
| 10 | -65.14 | 0.15 | air |  |
| 11 | 46.92 | 4.8 | 1.67003 / 47.3 | element 7 |
| 12 | -37.23 | 1.53 | 1.84666 / 23.9 | element 8 |
| 13 | 1209.76 | 1.6 | air |  |
| 14 | infinity | 36.1 | air | stop |
| 15 | 127.99 | 3.54 | 1.58913 / 61 | element 9 |
| 16 | -82.86 | 17.61 | air |  |
| 17 | -29.16 | 4.3 | 1.6228 / 57 | element 10 |
| 18 | -62.99 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 77.85 | mm | 0.311 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 139.43 | mm | 0.558 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 192.34 | mm | 0.769 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
