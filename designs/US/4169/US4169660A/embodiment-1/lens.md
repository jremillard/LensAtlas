# Zoom lens, 9 elements, 100 mm, f/3.5

- lens: US4169660A/embodiment-1
- source: US4169660A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Wide-angle zoom lens system". It has 9 elements
with spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of 37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 222.515 | 22.8 | 1.60311 / 60.7 | element 1 |
| 2 | -1136.472 | 1.9 | air |  |
| 3 | 6006.076 | 4.2 | 1.6968 / 55.6 | element 2 |
| 4 | 66.208 | 18.9 | air |  |
| 5 | 638.292 | 4.2 | 1.713 / 53.9 | element 3 |
| 6 | 157.237 | 15.8 | air |  |
| 7 | 102.236 | 10.8 | 1.74077 / 27.7 | element 4 |
| 8 | 198.108 | 91.3324 | air |  |
| 9 | 183.442 | 12.5 | 1.52 / 70.1 | element 5 |
| 10 | -619.365 | 0.3 | air |  |
| 11 | 81.072 | 13.6 | 1.52 / 70.1 | element 6 |
| 12 | 919.732 | 0.3 | air |  |
| 13 | 56.898 | 12.5 | 1.52 / 70.1 | element 7 |
| 14 | 97.45 | 10.8 | air |  |
| 15 | 1417.995 | 4.2 | 1.80518 / 25.5 | element 8 |
| 16 | 49.4 | 14.4 | air |  |
| 17 | 193.094 | 10.5 | 1.64831 / 33.8 | element 9 |
| 18 | -126.146 | 121.034432 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 121.0703 | mm | 0.484 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
