# Zoom lens, 10 elements, 1 to 2.71 mm, f/4.5

- lens: US4190323A/example-3
- source: US4190323A
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.71
- f_number: 4.5
- half_field_deg: 38 to 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle zoom lens with high
zoom ratio". It has 10 elements with spherical surfaces only. The focal length is 1 to 2.71 mm at
f/4.5, with a half field of 38 to 15.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 10, at the distance s10 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | s10 | d20 |
|---|---|---|---|---|---|---|
| 1 | 1 | 4.5 | 38 | 1.5647 | 1.53 | 1.595043 |
| 2 | 1.62 | 4.5 | not given | 0.6893 | 0.6546 | 2.135539 |
| 3 | 2.71 | 4.5 | 15.5 | 0.1193 | 0.0846 | 3.087667 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.2537 | 0.0694 | 1.816 / 46.6 | element 1 |
| 2 | 1.1609 | 0.1666 | air |  |
| 3 | 2.7666 | 0.2082 | 1.72916 / 54.7 | element 2 |
| 4 | -3.861 | 0.0035 | air |  |
| 5 | -7.2312 | 0.59 | 1.83481 / 42.7 | element 3 |
| 6 | 0.8623 | 0.2513 | air |  |
| 7 | -3.6135 | 0.0521 | 1.6968 / 55.5 | element 4 |
| 8 | 16.138 | 0.0153 | air |  |
| 9 | 1.468 | 0.1406 | 1.80518 / 25.4 | element 5 |
| 10 | 18.7409 | d10 | air |  |
| 11 | 1.7249 | 0.118 | 1.6968 / 55.5 | element 6 |
| 12 | -29.2377 | 0.0069 | air |  |
| 13 | 1.0075 | 0.1232 | 1.50048 / 65.9 | element 7 |
| 14 | 2.7792 | 0.0035 | air |  |
| 15 | 0.7513 | 0.118 | 1.48749 / 70.1 | element 8 |
| 16 | 1.3197 | 0.1045 | air |  |
| 17 | 6.2101 | 0.1683 | 1.84666 / 23.9 | element 9 |
| 18 | 0.633 | 0.0861 | air |  |
| 19 | 2.2208 | 0.1163 | 1.62588 / 35.7 | element 10 |
| 20 | -1.6372 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 1.62 | mm | 0.00648 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 2.71 | mm | 0.0108 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A second, fixed diaphragm with an opening of 0.281 stands 0.0521 behind the last surface at the
  wide end and moves with the second group in a ratio of 0.628.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 1.62657). The
  printed number is rounded.
