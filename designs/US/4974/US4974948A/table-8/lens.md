# Zoom lens, 6 elements, 39.46 to 40.53 mm, f/4

- lens: US4974948A/table-8
- source: US4974948A
- example: Table 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.46 to 40.53
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Asahi Kogaku-Kogyo Kabushiki Kaisha from the patent "Optical device for varying
magification". It has 6 elements with spherical surfaces only. The focal length is 39.46 to 40.53 mm
at f/4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d11 |
|---|---|---|---|---|---|
| 1 | 39.46 | 4 | not given | 0.79 | 21.317112 |
| 2 | 39.98 | 4 | not given | 3.58 | 19.02248 |
| 3 | 40.53 | 4 | not given | 6.38 | 16.656972 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.717 | 3.3 | 1.80922 / 39.6 | element 1 |
| 2 | 44.584 | 0.1 | air |  |
| 3 | 13.021 | 4 | 1.80401 / 42.2 | element 2 |
| 4 | 35.487 | 1.1 | 1.81265 / 25.4 | element 3 |
| 5 | 8.492 | 9.97 | air |  |
| 6 | -9.272 | 1.7 | 1.81265 / 25.4 | element 4 |
| 7 | -13.237 | 0.2 | air |  |
| 8 | -51.595 | 3.57 | 1.73234 / 54.7 | element 5 |
| 9 | -15.129 | d9 | air |  |
| 10 | -80.319 | 2.5 | 1.71615 / 53.8 | element 6 |
| 11 | -51.176 | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.46 | mm | 0.158 | printed | lens table of Table 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 190.13 | mm | 0.761 | printed | lens table of Table 8 in text.md |
| f_2 | focal length | position 2 | 39.98 | mm | 0.16 | printed | lens table of Table 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 190.13 | mm | 0.761 | printed | lens table of Table 8 in text.md |
| f_3 | focal length | position 3 | 40.53 | mm | 0.162 | printed | lens table of Table 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 190.13 | mm | 0.761 | printed | lens table of Table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 21.3171),
  `bf_2` (calculated 19.0225), `bf_3` (calculated 16.657). The patent means something else, or the
  number was misread.
