# Zoom lens, 15 elements, 28.6 to 131 mm, f/4 to 4.6

- lens: US4657351A/embodiment-1
- source: US4657351A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 28.6 to 131
- f_number: 4 to 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "High magnification change rate zoom lens
system". It has 15 elements with spherical surfaces only. The focal length is 28.6 to 131 mm at f/4
to 4.6. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 28.6 | 4 | not given | 0.5 | 21.68 | 14.77 | 37.140545 |
| 2 | 35 | not given | not given | 5.82 | 18.11 | 13.01 | 41.581626 |
| 3 | 50 | not given | not given | 14.43 | 12.77 | 9.75 | 49.714906 |
| 4 | 105 | not given | not given | 29.95 | 4.03 | 2.96 | 65.234075 |
| 5 | 131 | 4.6 | not given | 34.12 | 1.55 | 1.28 | 68.168038 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 324.78 | 1.5 | 1.86074 / 23 | element 1 |
| 2 | 88.38 | 2 | air |  |
| 3 | 151.51 | 8 | 1.713 / 53.97 | element 2 |
| 4 | -134.26 | 0.1 | air |  |
| 5 | 41.29 | 4.8 | 1.62041 / 60.29 | element 3 |
| 6 | 94.53 | d6 | air |  |
| 7 | 65.11 | 1 | 1.80411 / 46.43 | element 4 |
| 8 | 20.78 | 6 | air |  |
| 9 | -34.06 | 1 | 1.80411 / 46.43 | element 5 |
| 10 | 50.02 | 1 | air |  |
| 11 | 42.35 | 5 | 1.80518 / 25.36 | element 6 |
| 12 | -25.19 | 1 | 1.79668 / 45.52 | element 7 |
| 13 | 126.74 | d13 | air |  |
| 14 | 33.3 | 5 | 1.62041 / 60.29 | element 8 |
| 15 | -31.52 | 1 | air |  |
| 16 | -24.58 | 1.2 | 1.80518 / 25.36 | element 9 |
| 17 | -52.53 | d17 | air |  |
| 18 | 60.35 | 3.8 | 1.62041 / 60.29 | element 10 |
| 19 | -152.22 | 0.1 | air |  |
| 20 | 32.11 | 3.5 | 1.62041 / 60.29 | element 11 |
| 21 | 108.18 | 3.5 | air |  |
| 22 | -100.29 | 1 | 1.7443 / 49.46 | element 12 |
| 23 | 26.85 | 4.2 | air |  |
| 24 | -152.35 | 3.4 | 1.62041 / 60.29 | element 13 |
| 25 | -34.45 | 0.1 | air |  |
| 26 | 60.65 | 8 | 1.60311 / 60.68 | element 14 |
| 27 | -21.58 | 1 | 1.79631 / 40.98 | element 15 |
| 28 | -209.93 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.6 | mm | 0.114 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.5 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 50 | mm | 0.5 | printed | lens table of Embodiment 1 in text.md |
| f_4 | focal length | position 4 | 105 | mm | 0.5 | printed | lens table of Embodiment 1 in text.md |
| f_5 | focal length | position 5 | 131 | mm | 0.524 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is on the object side of the third lens group, which begins with
  surface 14.
- **Doubtful values:** a ray tracer gives other values than these: `f_4` (calculated 104.416), `f_5`
  (calculated 128.887). The patent means something else, or the number was misread.
