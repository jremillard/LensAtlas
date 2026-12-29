# Zoom lens, 11 elements, 24.7 to 48.5 mm

- lens: US4406523A/example-2
- source: US4406523A
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 24.7 to 48.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact wide-angle zoom lens".
It has 11 elements with spherical surfaces only. The focal length is 24.7 to 48.5 mm. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d21 |
|---|---|---|---|---|---|
| 1 | 24.7 | not given | not given | 22.11 | 37.728527 |
| 2 | 48.5 | not given | not given | 2.41 | 60.384899 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 165.691 | 1.7 | 1.59551 / 39.2 | element 1 |
| 2 | 35.91 | 3.25 | air |  |
| 3 | 77.409 | 4.62 | 1.65016 / 39.4 | element 2 |
| 4 | -191.023 | 0.1 | air |  |
| 5 | 54.535 | 1.6 | 1.697 / 48.5 | element 3 |
| 6 | 16.779 | 5.86 | air |  |
| 7 | 833.168 | 1.4 | 1.6779 / 55.3 | element 4 |
| 8 | 25.082 | 2.31 | air |  |
| 9 | 24.201 | 3.18 | 1.69895 / 30.1 | element 5 |
| 10 | 122.814 | d10 | air |  |
| 11 | 49.452 | 2.87 | 1.56873 / 63.2 | element 6 |
| 12 | -76.259 | 0.1 | air |  |
| 13 | 33.414 | 2.18 | 1.51633 / 64.1 | element 7 |
| 14 | 38.051 | 0.37 | air |  |
| 15 | 20.451 | 8.4 | 1.64769 / 33.8 | element 8 |
| 16 | -18.192 | 3.53 | 1.80518 / 25.4 | element 9 |
| 17 | 18.116 | 2.54 | air |  |
| 18 | -204.73 | 2.79 | 1.5263 / 51.2 | element 10 |
| 19 | -22.484 | 0.1 | air |  |
| 20 | -63.841 | 1.79 | 1.54072 / 47.2 | element 11 |
| 21 | -33.959 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.73 | mm | 0.0123 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 48.5 | mm | 0.194 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.73 | mm | 0.0243 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 37.7285),
  `bf_2` (calculated 60.3849). The patent means something else, or the number was misread.
