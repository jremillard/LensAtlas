# Zoom lens, 12 elements, 1 to 12.01 mm, f/1.7 to 1.83

- lens: US5583699A/embodiment-7
- source: US5583699A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.01
- f_number: 1.7 to 1.83
- half_field_deg: 32.9 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear-focus zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 1 to 12.01 mm at f/1.7 to 1.83, with a
half field of 32.9 to 3.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d18 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.7 | 32.9 | 0.16 | 5.81 | 1.94 | 1.01 | 0.8674974 |
| 2 | 3.11 | not given | not given | 3.48 | 2.49 | 1.26 | 1.69 | 0.8610981 |
| 3 | 12.01 | 1.83 | 3.1 | 5.69 | 0.27 | 1.73 | 1.22 | 0.8704902 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.879 | 0.302 | 1.84666 / 23.8 | element 1 |
| 2 | 6.6375 | 1.1117 | 1.51633 / 64.2 | element 2 |
| 3 | 22.8527 | 0.0404 | air |  |
| 4 | 13.2082 | 0.574 | 1.72 / 50.3 | element 3 |
| 5 | 46.766 | 0.0404 | air |  |
| 6 | 6.1788 | 0.8449 | 1.72 / 50.3 | element 4 |
| 7 | 20.8885 | d7 | air |  |
| 8 | 10.4085 | 0.1617 | 1.7725 / 49.6 | element 5 |
| 9 | 1.4575 | 0.827 | air |  |
| 10 | -4.4828 | 0.1415 | 1.6968 / 55.5 | element 6 |
| 11 | 3.5913 | 0.1698 | air |  |
| 12 | 3.1001 | 0.4042 | 1.84666 / 23.8 | element 7 |
| 13 | 17.0862 | d13 | air |  |
| 14 | infinity | 0.2449 | air | stop |
| 15 | 5.3231 | 0.4851 | 1.72 / 50.3 | element 8 |
| 16 | -5.3231 | 0.1067 | air |  |
| 17 | -3.0365 | 0.2021 | 1.68893 / 31.1 | element 9 |
| 18 | -4.7119 | d18 | air |  |
| 19 | 3.9957 | 0.1617 | 1.84666 / 23.8 | element 10 |
| 20 | 1.9037 | 0.5215 | 1.51633 / 64.2 | element 11 |
| 21 | -19.9577 | 0.0303 | air |  |
| 22 | 4.2388 | 0.4366 | 1.48749 / 70.2 | element 12 |
| 23 | -7.911 | d23 | air |  |
| 24 | infinity | 1.0106 | 1.51633 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 3.11 | mm | 0.0124 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 12.01 | mm | 0.048 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 3.19868). The
  focal length 3.11 is probably copied from the example before.
- The table of spaces prints 11.41 as the longest focal length, the heading 12.01. The heading fits.
