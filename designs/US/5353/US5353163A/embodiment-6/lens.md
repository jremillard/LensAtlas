# Zoom lens, 8 elements, 28.807 to 53.484 mm, f/3.6 to 6.69

- lens: US5353163A/embodiment-6
- source: US5353163A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.807 to 53.484
- f_number: 3.6 to 6.69
- half_field_deg: 36.3 to 2.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 8 elements with
spherical surfaces only. The focal length is 28.807 to 53.484 mm at f/3.6 to 6.69, with a half field
of 36.3 to 2.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d15 |
|---|---|---|---|---|---|
| 1 | 28.8067 | 3.6 | 36.3 | 13.8391 | 8.067764 |
| 2 | 37.9898 | not given | not given | 8.4471 | 19.861664 |
| 3 | 53.484 | 6.69 | 2.25 | 3.5471 | 39.759475 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.054 | 1.4 | 1.6968 / 55.6 | element 1 |
| 2 | 10.361 | 6 | air |  |
| 3 | -329.94 | 1.4 | 1.62041 / 60.1 | element 2 |
| 4 | 53.65 | 1 | air |  |
| 5 | 14.357 | 3.3 | 1.67003 / 47.1 | element 3 |
| 6 | -192.09 | 1.7 | air |  |
| 7 | -15.831 | 3.5 | 1.834 / 37.3 | element 4 |
| 8 | 12.497 | 4 | 1.51835 / 60.3 | element 5 |
| 9 | -19.372 | 0.2 | air |  |
| 10 | 39.206 | 2.3 | 1.65844 / 50.8 | element 6 |
| 11 | -17.082 | d11 | air |  |
| 12 | -25.204 | 2.3 | 1.80458 / 25.5 | element 7 |
| 13 | -18.69 | 5.1 | air |  |
| 14 | -14 | 1.3 | 1.834 / 37.3 | element 8 |
| 15 | -80.772 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8067 | mm | 0.115 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.0709 | mm | 0.0323 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 37.9898 | mm | 0.152 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.867 | mm | 0.0795 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 53.484 | mm | 0.214 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.7699 | mm | 0.159 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it at the image side in the first lens group. It does not say at what
  distance, so surface 11 next to it is used.
- Field: the patent prints 2ω = 4.5 degrees at the long end. That may be a misprint; it is kept.
