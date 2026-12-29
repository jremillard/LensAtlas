# Zoom lens, 14 elements, 11.275 to 64.35 mm, f/1.4

- lens: US4515446A/lens-table-1
- source: US4515446A
- example: Lens table 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.275 to 64.35
- f_number: 1.4
- half_field_deg: 29 to 5.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom objective". It has 14 elements with
spherical surfaces only. The focal length is 11.275 to 64.35 mm at f/1.4, with a half field of 29 to
5.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 11.275 | 1.4 | 29 | 0.664 | 26.005 | 1 | 11.076943 |
| 2 | 29.66 | 1.4 | not given | 20.758 | 13.492 | 7.091 | 11.077072 |
| 3 | 64.35 | 1.4 | 5.4 | 29.372 | 0.98 | 13.182 | 11.076964 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.762 | 2.15 | 1.80518 / 25.4 | element 1 |
| 2 | 49.927 | 10.5 | 1.51633 / 64.1 | element 2 |
| 3 | -174.969 | 0.15 | air |  |
| 4 | 46.034 | 6.5 | 1.6968 / 55.5 | element 3 |
| 5 | 400.457 | d5 | air |  |
| 6 | 60.091 | 1.1 | 1.7725 / 49.6 | element 4 |
| 7 | 16.952 | 5.54 | air |  |
| 8 | -18.446 | 1.1 | 1.7725 / 49.6 | element 5 |
| 9 | 27.383 | 4 | 1.84666 / 23.9 | element 6 |
| 10 | -111.505 | d10 | air |  |
| 11 | 209.999 | 3 | 1.7725 / 49.6 | element 7 |
| 12 | -41.363 | 0.15 | air |  |
| 13 | 31.501 | 4.2 | 1.7859 / 44.2 | element 8 |
| 14 | -62.815 | 1 | 1.84666 / 23.9 | element 9 |
| 15 | 173.867 | d15 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 14.799 | 2.2 | 1.6516 / 58.6 | element 10 |
| 18 | 19.175 | 0.15 | air |  |
| 19 | 9.781 | 2.2 | 1.60311 / 60.7 | element 11 |
| 20 | 17.041 | 1.5 | air |  |
| 21 | 51.584 | 1 | 1.84666 / 23.9 | element 12 |
| 22 | 8.196 | 5.04 | air |  |
| 23 | 31.529 | 0.8 | 1.60342 / 38 | element 13 |
| 24 | 14.583 | 3 | 1.66672 / 48.3 | element 14 |
| 25 | -19.379 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.275 | mm | 0.0451 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 29.66 | mm | 0.119 | printed | lens table of Lens table 1 in text.md |
| f_3 | focal length | position 3 | 64.35 | mm | 0.257 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
