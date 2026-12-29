# Zoom lens, 8 elements, 24.7 to 47 mm, f/4.01 to 7.63

- lens: US5353163A/embodiment-11
- source: US5353163A
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 47
- f_number: 4.01 to 7.63
- half_field_deg: 40.5 to 24.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 8 elements with
spherical surfaces only. The focal length is 24.7 to 47 mm at f/4.01 to 7.63, with a half field of
40.5 to 24.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 9. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 24.7 | 4.01 | 40.5 | 12.7137 | 5.857453 |
| 2 | 35 | not given | not given | 6.9873 | 19.737034 |
| 3 | 47 | 7.63 | 24.95 | 3.4812 | 35.909177 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.304 | 1.4 | 1.6968 / 55.6 | element 1 |
| 2 | 8.307 | 7.78 | air |  |
| 3 | 18.085 | 3 | 1.60342 / 38.1 | element 2 |
| 4 | -38.197 | 1.5 | air |  |
| 5 | -17.064 | 4.21 | 1.79631 / 40.9 | element 3 |
| 6 | 14.089 | 3.5 | 1.5186 / 70.1 | element 4 |
| 7 | -14.116 | 0.2 | air |  |
| 8 | 73.36 | 2.5 | 1.5186 / 70.1 | element 5 |
| 9 | -15.127 | d9 | air |  |
| 10 | -187.63 | 4 | 1.717 / 48.1 | element 6 |
| 11 | -17.504 | 0.5 | air |  |
| 12 | -19.518 | 1.3 | 1.7481 / 52.3 | element 7 |
| 13 | 119.152 | 6 | air |  |
| 14 | -12.112 | 1.2 | 1.713 / 54 | element 8 |
| 15 | -27.416 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Embodiment 11 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.8536 | mm | 0.0234 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 11 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.7293 | mm | 0.0789 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 47 | mm | 0.188 | printed | lens table of Embodiment 11 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 35.8952 | mm | 0.144 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it at the image side in the first lens group. It does not say at what
  distance, so surface 9 next to it is used.
