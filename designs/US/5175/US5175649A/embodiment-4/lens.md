# Zoom lens, 6 elements, 10 to 20 mm, f/4 to 5

- lens: US5175649A/embodiment-4
- source: US5175649A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 20
- f_number: 4 to 5
- half_field_deg: 23 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 6 elements with
spherical surfaces only. The focal length is 10 to 20 mm at f/4 to 5, with a half field of 23 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 10 | 4 | 23 | 16.492 | 4.894 | 1.16613 |
| 2 | not given | not given | not given | 7.639 | 7.71 | 1.145939 |
| 3 | 20 | 5 | 12 | 1 | 11.932 | 1.094429 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4331.5204 | 1 | 1.7725 / 49.66 | element 1 |
| 2 | 9.6465 | 3.0243 | air |  |
| 3 | 12.1915 | 1.9 | 1.80518 / 25.43 | element 2 |
| 4 | 20.0784 | d4 | air |  |
| 5 | infinity | 0.2 | air | stop |
| 6 | 23.7852 | 1.9 | 1.757 / 47.87 | element 3 |
| 7 | -21.9595 | 0.2 | air |  |
| 8 | 7.9079 | 3.4046 | 1.57309 / 42.57 | element 4 |
| 9 | -15.6754 | 3.6339 | 1.80518 / 25.43 | element 5 |
| 10 | 5.7775 | 5.6536 | air |  |
| 11 | 19.7842 | 1.9 | 1.7725 / 49.66 | element 6 |
| 12 | -41.9424 | d12 | air |  |
| 13 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 20 | mm | 0.08 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table has a third setting S between the two, but the patent does not print its focal length.
  Its spaces are d4 = 7.639, d12 = 7.71 mm.
- Stop: the patent marks this surface as the pupil.
- Focal length: the patent prints "10 ~ 10 mm". The tele end is 20 mm, as the spaces and the field
  show.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 19.87). The
  patent means something else, or the number was misread.
