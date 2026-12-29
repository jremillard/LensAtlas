# Zoom lens, 8 elements, 28.8 to 43.7 mm, f/3.6 to 5.46

- lens: US5353163A/embodiment-3
- source: US5353163A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 43.7
- f_number: 3.6 to 5.46
- half_field_deg: 36.75 to 26.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 8 elements with
spherical surfaces only. The focal length is 28.8 to 43.7 mm at f/3.6 to 5.46, with a half field of
36.75 to 26.8 degrees. The table gives 3 positions.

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
| 1 | 28.8 | 3.6 | 36.75 | 13.3643 | 4.36782 |
| 2 | 35.0001 | not given | not given | 8.1607 | 13.86517 |
| 3 | 43.7 | 5.46 | 26.8 | 3.3486 | 27.191903 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.764 | 1.4 | 1.6172 / 54 | element 1 |
| 2 | 12.978 | 7.5 | air |  |
| 3 | 14.053 | 2.9 | 1.77279 / 49.4 | element 2 |
| 4 | 60.943 | 2 | air |  |
| 5 | -17.855 | 2.8 | 1.80218 / 44.7 | element 3 |
| 6 | 12.454 | 4.7 | 1.5186 / 69.9 | element 4 |
| 7 | -19.794 | 0.2 | air |  |
| 8 | 54.636 | 2.2 | 1.64 / 60 | element 5 |
| 9 | -18.737 | d9 | air |  |
| 10 | -240.704 | 3.8 | 1.79631 / 40.9 | element 6 |
| 11 | -24.842 | 2 | air |  |
| 12 | -19.268 | 1 | 1.80454 / 39.6 | element 7 |
| 13 | 114.664 | 6.1 | air |  |
| 14 | -16 | 1.2 | 1.62041 / 60.1 | element 8 |
| 15 | -22.304 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.3696 | mm | 0.0175 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 35.0001 | mm | 0.14 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.8675 | mm | 0.0555 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 43.7 | mm | 0.175 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 27.195 | mm | 0.109 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it at the image side in the first lens group. It does not say at what
  distance, so surface 9 next to it is used.
