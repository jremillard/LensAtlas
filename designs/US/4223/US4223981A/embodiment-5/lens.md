# Zoom lens, 12 elements, 80 to 196.785 mm, f/4.5

- lens: US4223981A/embodiment-5
- source: US4223981A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 80 to 196.785
- f_number: 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Telephoto zoom lens". It has 12 elements with
spherical surfaces only. The focal length is 80 to 196.785 mm at f/4.5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 80 | 4.5 | not given | 6.317 | 37.867 | 11.205 | 45.355874 |
| 2 | 127.98 | 4.5 | not given | 30.317 | 22.768 | 2.304 | 44.541232 |
| 3 | 196.785 | 4.5 | not given | 44.317 | 1.103 | 9.997 | 42.751654 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.89 | 1.65 | 1.7557 / 27.2 | element 1 |
| 2 | 56.03 | 6.85 | 1.61375 / 56.3 | element 2 |
| 3 | -1109.13 | 0.12 | air |  |
| 4 | 128.23 | 4 | 1.5168 / 64.2 | element 3 |
| 5 | 657.62 | d5 | air |  |
| 6 | 123.19 | 1.33 | 1.72 / 52 | element 4 |
| 7 | 39.11 | 5.38 | air |  |
| 8 | -44.05 | 1.24 | 1.6 / 64.2 | element 5 |
| 9 | 41.86 | 3.2 | 1.76182 / 26.5 | element 6 |
| 10 | 401.44 | d10 | air |  |
| 11 | 180 | 4.5 | 1.62041 / 60.3 | element 7 |
| 12 | -51.24 | 1.25 | 1.62004 / 36.3 | element 8 |
| 13 | -109.709 | d13 | air |  |
| 14 | 43 | 5.3 | 1.56384 / 60.8 | element 9 |
| 15 | 942.715 | 1 | air |  |
| 16 | -153.439 | 2 | 1.7495 / 35 | element 10 |
| 17 | -587.55 | 57.8 | air |  |
| 18 | -24.4 | 2.4 | 1.713 / 53.9 | element 11 |
| 19 | -40.069 | 0.2 | air |  |
| 20 | 75.813 | 4 | 1.51823 / 59 | element 12 |
| 21 | -168.69 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80 | mm | 0.5 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 45.881 | mm | 0.184 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 127.98 | mm | 0.512 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.881 | mm | 0.184 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 196.785 | mm | 0.787 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 45.881 | mm | 0.184 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 45.3559),
  `bf_2` (calculated 44.5412), `f_3` (calculated 194.07), `bf_3` (calculated 42.7517). The first
  lens group comes out at 119.02 instead of the printed 120.192, the other groups are right. So one
  number of the first group is probably misprinted: a radius of 54.24 instead of 56.03 for surface 2
  would give all printed values.
