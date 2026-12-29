# Zoom lens, 9 elements, 9.279 to 26.242 mm, f/2.8

- lens: US4906079A/embodiment-1
- source: US4906079A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.279 to 26.242
- f_number: 2.8
- half_field_deg: 24.4 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements with
spherical surfaces only. The focal length is 9.279 to 26.242 mm at f/2.8, with a half field of 24.4
to 9.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 9.279 | 2.8 | 24.4 | 0.6 | 0.502 | 13.597 | 0.252522 |
| 2 | 15.554 | 2.8 | not given | 7.569 | 1.136 | 5.994 | 0.252298 |
| 3 | 26.242 | 2.8 | 9.1 | 13.367 | 0.5 | 0.832 | 0.252423 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.5528 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 16.9152 | 0.65 | air |  |
| 3 | 19.6785 | 4.7 | 1.6968 / 55.52 | element 2 |
| 4 | -244.2957 | d4 | air |  |
| 5 | 73.0405 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 8.7907 | 2.5 | air |  |
| 7 | -15.8099 | 1 | 1.6968 / 55.52 | element 4 |
| 8 | 27.5815 | d8 | air |  |
| 9 | 19.761 | 1.9 | 1.84666 / 23.78 | element 5 |
| 10 | -107.1367 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 11.3607 | 5.4561 | 1.834 / 37.16 | element 6 |
| 13 | -16.808 | 0.2 | air |  |
| 14 | -11.0821 | 1 | 1.84666 / 23.78 | element 7 |
| 15 | 10.7766 | 4.0108 | air |  |
| 16 | 81.4908 | 3 | 1.6968 / 55.52 | element 8 |
| 17 | -12.475 | 0.15 | air |  |
| 18 | 48.4255 | 2.1 | 1.6968 / 55.52 | element 9 |
| 19 | -39.9795 | 1 | air |  |
| 20 | infinity | 12 | 1.51633 / 64.15 |  |
| 21 | infinity | 0.3 | air |  |
| 22 | infinity | 6 | 1.54771 / 62.83 |  |
| 23 | infinity | 2.5 | air |  |
| 24 | infinity | 1 | 1.51633 / 64.15 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.279 | mm | 0.0371 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 15.554 | mm | 0.0622 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 26.242 | mm | 0.105 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 26.1333).
  Embodiments 1 and 2 print 26.242 and 26.134; the spaces give the two numbers the other way round.
