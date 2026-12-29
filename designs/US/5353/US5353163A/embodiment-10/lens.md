# Zoom lens, 8 elements, 24.7 to 47.001 mm, f/4 to 7.61

- lens: US5353163A/embodiment-10
- source: US5353163A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 47.001
- f_number: 4 to 7.61
- half_field_deg: 40.7 to 25.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 8 elements with
spherical surfaces only. The focal length is 24.7 to 47.001 mm at f/4 to 7.61, with a half field of
40.7 to 25.05 degrees. The table gives 3 positions.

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
| 1 | 24.7 | 4 | 40.7 | 12.7074 | 5.648134 |
| 2 | 34.9999 | not given | not given | 6.8392 | 19.640948 |
| 3 | 47.0006 | 7.61 | 25.05 | 3.2462 | 35.945188 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.276 | 1.4 | 1.5186 / 70.1 | element 1 |
| 2 | 8.605 | 8.3 | air |  |
| 3 | 17.141 | 3 | 1.60717 / 40.4 | element 2 |
| 4 | -50.434 | 1.5 | air |  |
| 5 | -18.928 | 3.3 | 1.79631 / 40.9 | element 3 |
| 6 | 12.348 | 4.5 | 1.5186 / 70.1 | element 4 |
| 7 | -15.644 | 0.2 | air |  |
| 8 | 62.738 | 2.8 | 1.5186 / 70.1 | element 5 |
| 9 | -15.275 | d9 | air |  |
| 10 | -242.922 | 3 | 1.67003 / 47.1 | element 6 |
| 11 | -17.147 | 0.5 | air |  |
| 12 | -19.696 | 1.3 | 1.7481 / 52.3 | element 7 |
| 13 | 119.721 | 6 | air |  |
| 14 | -11.661 | 1.2 | 1.6968 / 55.6 | element 8 |
| 15 | -25.029 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 34.9999 | mm | 0.14 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 47.0006 | mm | 0.188 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it at the image side in the first lens group. It does not say at what
  distance, so surface 9 next to it is used.
