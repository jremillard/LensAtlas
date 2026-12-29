# Zoom lens, 12 elements, 1 to 2.86 mm, f/1.45

- lens: US4854684A/example-3
- source: US4854684A
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.86
- f_number: 1.45
- half_field_deg: 23.25 to 8.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 12 elements with
spherical surfaces only. The focal length is 1 to 2.86 mm at f/1.45, with a half field of 23.25 to
8.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d13 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.45 | 23.25 | 0.25 | 1.69 | 0.34 | 0.38 | 0.568116 |
| 2 | 1.67 | 1.45 | not given | 1.06 | 0.88 | 0.68 | 0.04 | 0.566991 |
| 3 | 2.86 | 1.45 | 8.6 | 1.55 | 0.39 | 0.34 | 0.38 | 0.568251 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.375 | 0.15 | 1.80513 / 25.4 | element 1 |
| 2 | 3.441 | 0.71 | 1.51633 / 64.1 | element 2 |
| 3 | -10.836 | 0.02 | air |  |
| 4 | 2.999 | 0.45 | 1.63854 / 55.4 | element 3 |
| 5 | 19.212 | d5 | air |  |
| 6 | -32.391 | 0.11 | 1.6968 / 55.5 | element 4 |
| 7 | 1.295 | 0.28 | air |  |
| 8 | -1.718 | 0.09 | 1.49831 / 65 | element 5 |
| 9 | 1.718 | 0.17 | 1.84666 / 23.9 | element 6 |
| 10 | 5.535 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 10.772 | 0.19 | 1.65844 / 50.9 | element 7 |
| 13 | -3.837 | d13 | air |  |
| 14 | 1.452 | 0.35 | 1.65844 / 50.9 | element 8 |
| 15 | -5.79 | 0.03 | air |  |
| 16 | -3.02 | 0.11 | 1.7552 / 27.5 | element 9 |
| 17 | 3.438 | 0.69 | air |  |
| 18 | 6.897 | 0.11 | 1.80518 / 25.4 | element 10 |
| 19 | 1.644 | 0.1 | air |  |
| 20 | 3.885 | 0.33 | 1.60311 / 60.7 | element 11 |
| 21 | -2.325 | 0.02 | air |  |
| 22 | 1.544 | 0.39 | 1.6968 / 55.5 | element 12 |
| 23 | -24.622 | 0.22 | air |  |
| 24 | infinity | 0.59 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 1.67 | mm | 0.00668 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 2.86 | mm | 0.0114 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- The back focus, with the glass plate at the end counted as the same path in air: 1.18.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints 0.06 for d5 of position 2 (the page was checked), a misprint of 1.06: with 1.06
  the printed focal length follows, and d5 and d10 together are the same at all positions.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 2.84848). The
  printed spaces have only two decimals.
