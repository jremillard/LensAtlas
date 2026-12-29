# Zoom lens, 13 elements, 51.6 to 195.09 mm, f/4

- lens: US4571033A/example-2
- source: US4571033A
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.6 to 195.09
- f_number: 4
- half_field_deg: 22.7 to 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 51.6 to 195.09 mm at f/4, with a half field of 22.7 to 6.3
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 51.6 | 4 | 22.7 | 1.541 | 42.732 | 3 | 47.77742 |
| 2 | 100 | 4 | not given | 21.541 | 25.023 | 20.709 | 47.777259 |
| 3 | 195.09 | 4 | 6.3 | 37.32 | 5.681 | 40.055 | 47.773678 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.0513 | 2.8 | 1.80518 / 25.4 | element 1 |
| 2 | 59.5519 | 6.3 | 1.43387 / 95.1 | element 2 |
| 3 | 926.53642 | 0.1 | air |  |
| 4 | 63.89169 | 5.6 | 1.60562 / 43.7 | element 3 |
| 5 | -1078.87057 | d5 | air |  |
| 6 | 607.48246 | 4 | 1.84666 / 23.9 | element 4 |
| 7 | -45.99987 | 1.5 | 1.6968 / 55.5 | element 5 |
| 8 | 51.2521 | 3.983 | air |  |
| 9 | -42.48356 | 1.5 | 1.7725 / 49.6 | element 6 |
| 10 | 172.62281 | d10 | air |  |
| 11 | 102.34454 | 1.5 | 1.84666 / 23.9 | element 7 |
| 12 | 43.29393 | 6 | 1.618 / 63.4 | element 8 |
| 13 | -108.15183 | 0.1 | air |  |
| 14 | 197.30914 | 4 | 1.7725 / 49.6 | element 9 |
| 15 | -97.89799 | d15 | air |  |
| 16 | 23.46285 | 6.5 | 1.6228 / 57 | element 10 |
| 17 | -53.25571 | 2.5 | 1.7725 / 49.6 | element 11 |
| 18 | 23.871 | 20.132 | air |  |
| 19 | -173.49776 | 4.5 | 1.61375 / 56.4 | element 12 |
| 20 | -26.03247 | 4.345 | air |  |
| 21 | -22.97578 | 4.18 | 1.7725 / 49.6 | element 13 |
| 22 | -47.50335 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.6 | mm | 0.206 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.5 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 195.09 | mm | 0.78 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the field as 12.6 to 45.4 degrees, in the wrong order for the focal lengths.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 98.9855). The
  patent means something else, or the number was misread.
