# Zoom lens, 13 elements, 50 to 135 mm, f/3.5

- lens: US4448495A/embodiment-2
- source: US4448495A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 50 to 135
- f_number: 3.5
- half_field_deg: 24.3 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Zoom lens system capable of very close range
photography". It has 13 elements with spherical surfaces only. The focal length is 50 to 135 mm at
f/3.5, with a half field of 24.3 to 8.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | object distance | d5 | d11 | d13 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 50 | 3.5 | 24.3 | infinity | 1.708 | 32.697 | 9.198 | 40.073 |
| 2 | 135 | 3.5 | 8.8 | infinity | 37.706 | 3.338 | 2.559 | 40.073 |
| 3 | not given | 3.5 | not given | 421.243 | 6.488 | 35.699 | 10.997 | 40.073 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.7 | 1.75 | 1.80518 / 25.5 | element 1 |
| 2 | 55.25 | 8 | 1.6779 / 55.5 | element 2 |
| 3 | 290.506 | 0.1 | air |  |
| 4 | 71.202 | 5.2 | 1.66672 / 48.4 | element 3 |
| 5 | 480.487 | d5 | air |  |
| 6 | -679.158 | 1.3 | 1.6968 / 55.6 | element 4 |
| 7 | 22.576 | 4.55 | air |  |
| 8 | -260.766 | 1.2 | 1.6583 / 57.3 | element 5 |
| 9 | 72.886 | 0.5 | air |  |
| 10 | 32.797 | 3.2 | 1.80518 / 25.5 | element 6 |
| 11 | 102.552 | d11 | air |  |
| 12 | -49.062 | 1.2 | 1.67025 / 57.5 | element 7 |
| 13 | -140.757 | d13 | air |  |
| 14 | 520.3 | 3.2 | 1.6223 / 53.1 | element 8 |
| 15 | -47.86 | 0.1 | air |  |
| 16 | 37.413 | 6 | 1.51454 / 54.6 | element 9 |
| 17 | 765.579 | 0.1 | air |  |
| 18 | 24.293 | 5.5 | 1.51823 / 59 | element 10 |
| 19 | -248.661 | 2 | 1.79504 / 28.4 | element 11 |
| 20 | 28.696 | 35 | air |  |
| 21 | -17.69 | 2 | 1.67003 / 47.2 | element 12 |
| 22 | -24.516 | 0.1 | air |  |
| 23 | 248.76 | 4.5 | 1.6228 / 56.9 | element 13 |
| 24 | -58.913 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50 | mm | 0.5 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.073 | mm | 0.16 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.073 | mm | 0.16 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Position 3 is the setting for very close objects, "R = 0.6 m". R is taken as the distance from the
  object to the image: with the object distance that follows from it, 421.243, the image is at the
  printed place.
