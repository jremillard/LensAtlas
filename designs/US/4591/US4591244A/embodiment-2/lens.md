# Zoom lens, 16 elements, 10.71 to 101.85 mm, f/1.6 to 2

- lens: US4591244A/embodiment-2
- source: US4591244A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.71 to 101.85
- f_number: 1.6 to 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Zoom lens". It has 16 elements with spherical
surfaces only. The focal length is 10.71 to 101.85 mm at f/1.6 to 2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 10.71 | 1.6 | not given | 1.00224 | 44.86062 | 4.8377 | 20.899936 |
| 2 | 33.03 | not given | not given | 28.21081 | 12.83591 | 9.65383 | 20.899946 |
| 3 | 101.85 | 2 | not given | 42.47571 | 3.38776 | 4.83709 | 20.899934 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.03554 | 1.4 | 1.80518 / 25.36 | element 1 |
| 2 | 54.14096 | 11 | 1.60311 / 60.68 | element 2 |
| 3 | -279.33036 | 0.1 | air |  |
| 4 | 50.6485 | 6.9 | 1.60311 / 60.68 | element 3 |
| 5 | 168.39185 | d5 | air |  |
| 6 | 111.32572 | 1 | 1.713 / 53.97 | element 4 |
| 7 | 15.65706 | 6.3 | air |  |
| 8 | -20.70523 | 1 | 1.60311 / 60.68 | element 5 |
| 9 | 18.05059 | 4.6 | 1.72825 / 28.34 | element 6 |
| 10 | 3166.4458 | d10 | air |  |
| 11 | -28.21079 | 1 | 1.713 / 53.97 | element 7 |
| 12 | 40.95354 | 3 | 1.7552 / 27.64 | element 8 |
| 13 | -364.36194 | d13 | air |  |
| 14 | -131.84266 | 3.8 | 1.6779 / 55.61 | element 9 |
| 15 | -30.60149 | 0.1 | air |  |
| 16 | 89.01062 | 8.6 | 1.56384 / 60.82 | element 10 |
| 17 | -21.83033 | 1 | 1.7552 / 27.64 | element 11 |
| 18 | -89.13951 | 0.1 | air |  |
| 19 | 37.5094 | 5 | 1.6779 / 55.61 | element 12 |
| 20 | -545.69064 | 22.29852 | air |  |
| 21 | 961.83658 | 1 | 1.75692 / 31.7 | element 13 |
| 22 | 27.18038 | 4.99746 | air |  |
| 23 | 42.60442 | 3.6 | 1.51454 / 54.62 | element 14 |
| 24 | -55.5248 | 0.1 | air |  |
| 25 | 31.98664 | 6.2 | 1.50137 / 56.46 | element 15 |
| 26 | -21.49719 | 1 | 1.79668 / 45.52 | element 16 |
| 27 | -53.01002 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.71 | mm | 0.0428 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 21 | mm | 0.084 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 33.03 | mm | 0.132 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21 | mm | 0.084 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 101.85 | mm | 0.407 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 21 | mm | 0.084 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 20.8999),
  `bf_2` (calculated 20.8999), `bf_3` (calculated 20.8999). The patent means something else, or the
  number was misread.
