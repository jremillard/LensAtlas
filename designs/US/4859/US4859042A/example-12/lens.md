# Zoom lens, 13 elements, 10.18 to 29.82 mm, f/1.6 to 2

- lens: US4859042A/example-12
- source: US4859042A
- example: Example 12, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10.18 to 29.82
- f_number: 1.6 to 2
- half_field_deg: 21.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 10.18 to 29.82 mm at f/1.6 to 2, with a half field of 21.45
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d21 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.18 | 1.6 | 21.45 | 0.3 | 14.73 | 4.73 | 2.5 | 10.852926 |
| 2 | 29.82 | 2 | not given | 11.55 | 3.48 | 5.36 | 1.88 | 10.858031 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.56 | 1.3 | 1.80518 / 25.4 | element 1 |
| 2 | 25.86 | 5.5 | 1.62299 / 58.2 | element 2 |
| 3 | -79.75 | 0.15 | air |  |
| 4 | 22.44 | 4.1 | 1.62374 / 47.1 | element 3 |
| 5 | 92.67 | d5 | air |  |
| 6 | 81.25 | 0.7 | 1.7859 / 44.2 | element 4 |
| 7 | 9.33 | 2.8 | air |  |
| 8 | -11.43 | 0.6 | 1.70154 / 41.2 | element 5 |
| 9 | 11.8 | 2.4 | 1.84666 / 23.9 | element 6 |
| 10 | -35.32 | d10 | air |  |
| 11 | -7.24 | 0.65 | 1.713 / 53.8 | element 7 |
| 12 | -9.3 | 0.15 | air |  |
| 13 | -21.27 | 2.1 | 1.5927 / 35.2 | element 8 |
| 14 | -12.35 | 1 | air |  |
| 15 | infinity | 1.5 | air | stop |
| 16 | 16.8 | 4 | 1.6223 / 53.2 | element 9 |
| 17 | -81.1 | 0.15 | air |  |
| 18 | 17.04 | 2.9 | 1.51742 / 52.4 | element 10 |
| 19 | -216.54 | 0.68 | air |  |
| 20 | -64.69 | 0.7 | 1.84666 / 23.9 | element 11 |
| 21 | 11.7 | d21 | air |  |
| 22 | 47.83 | 2.7 | 1.51633 / 64.1 | element 12 |
| 23 | -23.75 | 0.15 | air |  |
| 24 | 16.08 | 2.4 | 1.48749 / 70.2 | element 13 |
| 25 | -281.01 | d25 | air |  |
| 26 | infinity | 5.5 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.18 | mm | 0.0407 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 29.82 | mm | 0.119 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
