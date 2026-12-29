# Zoom lens, 15 elements, 50 to 150 mm, f/4.1

- lens: US4629294A/example-3
- source: US4629294A
- example: Example 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 50 to 150
- f_number: 4.1
- half_field_deg: 23.4 to 8.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements with spherical
surfaces only. The focal length is 50 to 150 mm at f/4.1, with a half field of 23.4 to 8.2 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d24 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 50 | 4.1 | 23.4 | 2.2983 | 26.4984 | 16.5886 | 37.624517 |
| 2 | 100 | 4.1 | not given | 21.2566 | 10.0526 | 16.6232 | 49.689254 |
| 3 | 150 | 4.1 | 8.2 | 31.465 | 1.1971 | 2.4694 | 70.357036 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 228.788 | 2.86 | 1.80518 / 25.4 | element 1 |
| 2 | 74.185 | 6.77 | 1.62299 / 58.2 | element 2 |
| 3 | -865.877 | 0.15 | air |  |
| 4 | 50.118 | 6.43 | 1.61117 / 55.9 | element 3 |
| 5 | 207.889 | d5 | air |  |
| 6 | 127.402 | 1.8 | 1.883 / 40.8 | element 4 |
| 7 | 23.253 | 6.67 | air |  |
| 8 | -72.016 | 1.5 | 1.834 / 37.2 | element 5 |
| 9 | 70.019 | 1.93 | air |  |
| 10 | 45.551 | 4.39 | 1.84666 / 23.9 | element 6 |
| 11 | -45.27 | 1.63 | air |  |
| 12 | -35.38 | 1.3 | 1.834 / 37.2 | element 7 |
| 13 | -236.298 | d13 | air |  |
| 14 | 75.5 | 2.73 | 1.61484 / 51.2 | element 8 |
| 15 | -267.791 | 0.15 | air |  |
| 16 | 48.745 | 2.52 | 1.61484 / 51.2 | element 9 |
| 17 | 150.175 | 0.15 | air |  |
| 18 | 32.305 | 2.27 | 1.61293 / 37 | element 10 |
| 19 | 52.021 | 0.15 | air |  |
| 20 | 24.694 | 6.22 | 1.51742 / 52.4 | element 11 |
| 21 | -220.795 | 6.57 | 1.84666 / 23.9 | element 12 |
| 22 | 18.252 | 4.49 | air |  |
| 23 | 142.796 | 2.64 | 1.58215 / 42.1 | element 13 |
| 24 | -40.133 | d24 | air |  |
| 25 | -49.64 | 1.4 | 1.6583 / 53.4 | element 14 |
| 26 | 136.207 | 3.05 | 1.8061 / 40.9 | element 15 |
| 27 | -100.624 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50 | mm | 0.5 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.5 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 150 | mm | 0.6 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 101.597), `f_3`
  (calculated 151.07). The patent probably names the positions by rounded focal lengths.
