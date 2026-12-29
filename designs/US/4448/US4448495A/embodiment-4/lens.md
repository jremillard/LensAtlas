# Zoom lens, 15 elements, 50 to 135 mm, f/3.5

- lens: US4448495A/embodiment-4
- source: US4448495A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 50 to 135
- f_number: 3.5
- half_field_deg: 24.2 to 8.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Zoom lens system capable of very close range
photography". It has 15 elements with spherical surfaces only. The focal length is 50 to 135 mm at
f/3.5, with a half field of 24.2 to 8.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d5 | d11 | d13 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 50 | 3.5 | 24.2 | infinity | 1.673 | 32.651 | 9.207 | 40 |
| 2 | 135 | 3.5 | 8.75 | infinity | 37.672 | 3.292 | 2.567 | 40 |
| 3 | not given | 3.5 | not given | 422.525 | 6.353 | 35.91 | 10.948 | 40 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.081 | 1.75 | 1.80518 / 25.5 | element 1 |
| 2 | 54.849 | 8 | 1.6779 / 55.5 | element 2 |
| 3 | 282.548 | 0.1 | air |  |
| 4 | 72.149 | 5.2 | 1.66672 / 48.4 | element 3 |
| 5 | 501.276 | d5 | air |  |
| 6 | -651.355 | 1.3 | 1.6968 / 55.6 | element 4 |
| 7 | 22.627 | 4.55 | air |  |
| 8 | -236.588 | 1.2 | 1.6583 / 57.3 | element 5 |
| 9 | 73.295 | 0.5 | air |  |
| 10 | 33.063 | 3.2 | 1.80518 / 25.5 | element 6 |
| 11 | 107.604 | d11 | air |  |
| 12 | -49.39 | 1.2 | 1.67025 / 57.5 | element 7 |
| 13 | -143.455 | d13 | air |  |
| 14 | 302.318 | 3.2 | 1.717 / 47.9 | element 8 |
| 15 | -56.42 | 0.1 | air |  |
| 16 | 42.09 | 5 | 1.5725 / 46.2 | element 9 |
| 17 | -91.578 | 1 | 1.79631 / 40.8 | element 10 |
| 18 | 282.945 | 0.1 | air |  |
| 19 | 25.063 | 5.5 | 1.51823 / 59 | element 11 |
| 20 | -457.824 | 1 | air |  |
| 21 | -361.839 | 2 | 1.79504 / 28.4 | element 12 |
| 22 | 30.961 | 10 | air |  |
| 23 | 165.161 | 3 | 1.5168 / 64.2 | element 13 |
| 24 | -133.734 | 19.764 | air |  |
| 25 | -17.944 | 2 | 1.67003 / 47.2 | element 14 |
| 26 | -26.804 | 0.1 | air |  |
| 27 | -180.359 | 4.5 | 1.66755 / 41.9 | element 15 |
| 28 | -49.376 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50 | mm | 0.5 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40 | mm | 0.16 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40 | mm | 0.16 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Position 3 is the setting for very close objects, "R = 0.6 m". R is taken as the distance from the
  object to the image: with the object distance that follows from it, 422.525, the image is at the
  printed place.
