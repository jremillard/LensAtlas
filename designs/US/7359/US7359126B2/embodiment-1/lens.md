# Zoom projection lens, 15 elements, 1 to 1.8 mm, f/3.59

- lens: US7359126B2/embodiment-1
- source: US7359126B2
- example: Embodiment 1, in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 1 to 1.8
- f_number: 2.5 to 3.59
- half_field_deg: 30.8 to 18.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Fujinon Corporation from the patent "Projection zoom lens and projection
display device which uses same". It has 15 elements with spherical surfaces only. The focal length
is 1 to 1.8 mm at f/2.5 to 3.59, with a half field of 30.8 to 18.2 degrees. The table gives 4
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d11 | d16 | d19 | d26 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.5 | 30.8 | 0.7721 | 0.8993 | 1.0828 | 0.0214 | 0.0162 | 0.003191 |
| 2 | 1.215 | not given | not given | 0.6748 | 0.3278 | 1.0783 | 0.371 | 0.3396 | 0.003293 |
| 3 | 1.48 | not given | not given | 0.5532 | 0.016 | 0.8846 | 0.9149 | 0.4228 | 0.003808 |
| 4 | 1.8 | 3.59 | 18.2 | 0.374 | 0.0707 | 0.4719 | 1.6926 | 0.1823 | 0.004587 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.8184 | 0.4815 | 1.48749 / 70.2 | element 1 |
| 2 | 21.9359 | 0.0108 | air |  |
| 3 | 1.7871 | 0.0998 | 1.6516 / 58.5 | element 2 |
| 4 | 1.1312 | 0.3322 | air |  |
| 5 | 3.173 | 0.0836 | 1.713 / 53.9 | element 3 |
| 6 | 1.4978 | 0.3582 | air |  |
| 7 | -2.7632 | 0.0728 | 1.80809 / 22.8 | element 4 |
| 8 | 2.7632 | d8 | air |  |
| 9 | -5.3595 | 0.0809 | 1.79952 / 42.2 | element 5 |
| 10 | 5.3595 | 0.3626 | 1.69895 / 30.1 | element 6 |
| 11 | -1.9863 | d11 | air |  |
| 12 | 2.0543 | 0.2122 | 1.6727 / 32.1 | element 7 |
| 13 | 18.5933 | 0.0108 | air |  |
| 14 | 1.6113 | 0.0621 | 1.618 / 63.4 | element 8 |
| 15 | 1.2086 | 0.8904 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 4.5128 | 0.2562 | 1.43875 / 95 | element 9 |
| 18 | -1.1867 | 0.081 | 1.60562 / 43.7 | element 10 |
| 19 | -1.692 | d19 | air |  |
| 20 | 1.7595 | 0.0512 | 1.8061 / 33.3 | element 11 |
| 21 | 1.2659 | 0.2582 | air |  |
| 22 | -1.006 | 0.0864 | 1.788 / 47.4 | element 12 |
| 23 | 3.0168 | 0.3832 | 1.43875 / 95 | element 13 |
| 24 | -1.328 | 0.0109 | air |  |
| 25 | 7.643 | 0.4686 | 1.497 / 81.6 | element 14 |
| 26 | -1.4602 | d26 | air |  |
| 27 | 2.7022 | 0.295 | 1.43875 / 95 | element 15 |
| 28 | -8.0474 | 1.3059 | air |  |
| 29 | infinity | 1.4948 | 1.51633 / 64.1 |  |
| 30 | infinity | 0.6475 | 1.835 / 43 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.7 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 1.215 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.7 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 1.48 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.7 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_4 | focal length | position 4 | 1.8 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 2.7 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 2.64775),
  `bf_2` (calculated 2.64785), `bf_3` (calculated 2.64837). The patent means something else, or the
  number was misread.
- F-numbers and half fields are from the text about the aberration plots. It gives those of the two
  ends of the zoom range only.
