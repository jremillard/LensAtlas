# Zoom lens, 12 elements, 71.7 to 204 mm, f/4

- lens: US4629292A/embodiment-4
- source: US4629292A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.7 to 204
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Small telephoto zoom lens". It has 12 elements
with spherical surfaces only. The focal length is 71.7 to 204 mm at f/4. The table gives 3
positions.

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
| 1 | 71.7 | 4 | not given | 2.268 | 27.564 | 20.376 | 52.731747 |
| 2 | 121.491 | 4 | not given | 30.238 | 17.77 | 2.2 | 53.185022 |
| 3 | 204 | 4 | not given | 46.82 | 1.249 | 2.138 | 54.498282 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 171.568 | 2.5 | 1.76812 / 26.6 | element 1 |
| 2 | 73.817 | 6.5 | 1.58913 / 61.3 | element 2 |
| 3 | -925.039 | 0.2 | air |  |
| 4 | 91.728 | 5 | 1.58913 / 61.3 | element 3 |
| 5 | 4098.14 | d5 | air |  |
| 6 | -296.48 | 3.6 | 1.84666 / 23.8 | element 4 |
| 7 | -38.434 | 1.5 | 1.713 / 53.9 | element 5 |
| 8 | 51.623 | 3.8 | air |  |
| 9 | -44.924 | 1.5 | 1.6968 / 55.5 | element 6 |
| 10 | 321.94 | d10 | air |  |
| 11 | 110.569 | 6.1 | 1.56883 / 56 | element 7 |
| 12 | -29.017 | 1.5 | 1.7552 / 27.5 | element 8 |
| 13 | -53.653 | d13 | air |  |
| 14 | 34.525 | 6 | 1.56883 / 56 | element 9 |
| 15 | 2109.995 | 5.61 | air |  |
| 16 | -119.345 | 1.97 | 1.80518 / 25.5 | element 10 |
| 17 | 190.289 | 25.96 | air |  |
| 18 | 98.76 | 4.93 | 1.58144 / 40.9 | element 11 |
| 19 | -67.111 | 8.81 | air |  |
| 20 | -26.478 | 1.97 | 1.713 / 53.9 | element 12 |
| 21 | -59.678 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.7 | mm | 0.287 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 52.487 | mm | 0.21 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 121.491 | mm | 0.486 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.487 | mm | 0.21 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 204 | mm | 0.816 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.487 | mm | 0.21 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 52.7317),
  `bf_2` (calculated 53.185), `f_3` (calculated 206.863), `bf_3` (calculated 54.4983). With an index
  of 1.76182 for surface 1, the glass that the other embodiments have at this place, all printed
  values are right, so 1.76812 is probably a misprint.
