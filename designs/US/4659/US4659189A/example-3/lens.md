# Zoom lens, 15 elements, 100 to 300 mm, f/5.6

- lens: US4659189A/example-3
- source: US4659189A
- example: Example 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 300
- f_number: 5.6
- half_field_deg: 12.2 to 4.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of reduced total length". It has 15
elements with spherical surfaces only. The focal length is 100 to 300 mm at f/5.6, with a half field
of 12.2 to 4.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 5.6 | 12.2 | 2.1914 | 34.8926 | 9.6343 | 82.535219 |
| 2 | 200 | 5.6 | not given | 44.1 | 17.3189 | 6.2537 | 82.542733 |
| 3 | 300 | 5.6 | 4.125 | 57.9814 | 0.05 | 16.7544 | 82.090521 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.274 | 2.95 | 1.80518 / 25.4 | element 1 |
| 2 | 73.48 | 0.1 | air |  |
| 3 | 73.48 | 7.27 | 1.43387 / 95.1 | element 2 |
| 4 | -985.588 | 0.2 | air |  |
| 5 | 122.662 | 4.91 | 1.51633 / 64.1 | element 3 |
| 6 | -3316.274 | d6 | air |  |
| 7 | -324.819 | 1.47 | 1.6968 / 55.5 | element 4 |
| 8 | 52.115 | 5.22 | air |  |
| 9 | -52.29 | 1.47 | 1.6968 / 55.5 | element 5 |
| 10 | 56.11 | 3.54 | 1.84666 / 23.9 | element 6 |
| 11 | -1062.402 | d11 | air |  |
| 12 | 99.604 | 6.88 | 1.497 / 81.6 | element 7 |
| 13 | -30.221 | 2.36 | 1.834 / 37.2 | element 8 |
| 14 | -51.344 | d14 | air |  |
| 15 | 24.228 | 8.36 | 1.60311 / 60.7 | element 9 |
| 16 | -238.298 | 1.47 | 1.7725 / 49.6 | element 10 |
| 17 | 73.152 | 1.18 | air |  |
| 18 | 42.215 | 2.06 | 1.834 / 37.2 | element 11 |
| 19 | 15.544 | 6.68 | 1.60729 / 49.2 | element 12 |
| 20 | 55.473 | 5.75 | air |  |
| 21 | 425.219 | 3.44 | 1.57501 / 41.5 | element 13 |
| 22 | -48.214 | 5.48 | air |  |
| 23 | -21.253 | 0.98 | 1.816 / 46.6 | element 14 |
| 24 | 29.054 | 4.91 | 1.62004 / 36.3 | element 15 |
| 25 | -40.38 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 300 | mm | 1.2 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 298.694). The
  patent means something else, or the number was misread.
