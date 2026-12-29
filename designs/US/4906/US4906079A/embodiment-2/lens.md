# Zoom lens, 9 elements, 9.298 to 26.134 mm, f/2

- lens: US4906079A/embodiment-2
- source: US4906079A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.298 to 26.134
- f_number: 2
- half_field_deg: 24.3 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements with
spherical surfaces only. The focal length is 9.298 to 26.134 mm at f/2, with a half field of 24.3 to
9.1 degrees. The table gives 3 positions.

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
| 1 | 9.298 | 2 | 24.3 | 0.6 | 0.507 | 14.577 | 0.24341 |
| 2 | 15.504 | 2 | not given | 8.164 | 1.276 | 6.245 | 0.243119 |
| 3 | 26.134 | 2 | 9.1 | 14.352 | 0.5 | 0.832 | 0.243542 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.6083 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 17.3958 | 0.9 | air |  |
| 3 | 19.7348 | 5.9 | 1.6968 / 55.52 | element 2 |
| 4 | 464.3241 | d4 | air |  |
| 5 | 30.9991 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 8.3828 | 3.5 | air |  |
| 7 | -15.783 | 1 | 1.6968 / 55.52 | element 4 |
| 8 | 35.437 | d8 | air |  |
| 9 | 23.39 | 2 | 1.84666 / 23.78 | element 5 |
| 10 | -119.7807 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 19.0913 | 9.6237 | 1.834 / 37.16 | element 6 |
| 13 | -21.6849 | 0.4 | air |  |
| 14 | -11.8618 | 1 | 1.84666 / 23.78 | element 7 |
| 15 | 17.4006 | 2.2789 | air |  |
| 16 | 52.7559 | 4 | 1.6968 / 55.52 | element 8 |
| 17 | -13.2555 | 0.15 | air |  |
| 18 | 33.7589 | 2.9 | 1.6968 / 55.52 | element 9 |
| 19 | -35.5295 | 1 | air |  |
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
| f_1 | focal length | position 1 | 9.298 | mm | 0.0372 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 15.504 | mm | 0.062 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 26.134 | mm | 0.105 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 26.2412).
  Embodiments 1 and 2 print 26.242 and 26.134; the spaces give the two numbers the other way round.
