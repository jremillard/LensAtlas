# Zoom lens, 12 elements, 103 to 289.99 mm, f/4.6 to 5.7

- lens: US5347399A/example-9
- source: US5347399A
- example: Example 9, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 289.99
- f_number: 4.6 to 5.7
- half_field_deg: 11.9 to 5.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 103 to 289.99 mm at f/4.6 to 5.7, with a
half field of 11.9 to 5.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 103 | 4.6 | 11.9 | 3.42 | 42.75 | 48.74 | 48.602036 |
| 2 | 210 | 5.1 | not given | 21.62 | 15.7 | 49.74 | 56.443432 |
| 3 | 289.99 | 5.7 | 5.8 | 25.46 | 1.4 | 50.61 | 66.009805 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.313 | 6 | 1.58913 / 61.2 | element 1 |
| 2 | -593.956 | 0.2 | air |  |
| 3 | 131.475 | 7.35 | 1.497 / 81.6 | element 2 |
| 4 | -119.943 | 1.46 | air |  |
| 5 | -115.09 | 2.3 | 1.84666 / 23.9 | element 3 |
| 6 | -407.937 | d6 | air |  |
| 7 | 480.577 | 4.93 | 1.80518 / 25.4 | element 4 |
| 8 | -45.786 | 1.5 | 1.6968 / 55.5 | element 5 |
| 9 | 53.186 | 4.43 | air |  |
| 10 | -48.92 | 1.5 | 1.7725 / 49.6 | element 6 |
| 11 | 215.808 | d11 | air |  |
| 12 | 97.078 | 3.8 | 1.618 / 63.4 | element 7 |
| 13 | -139.717 | 0.2 | air |  |
| 14 | 41.128 | 6.97 | 1.497 / 81.6 | element 8 |
| 15 | -72.166 | 0.64 | air |  |
| 16 | -70.268 | 1.4 | 1.80518 / 25.4 | element 9 |
| 17 | -1119.96 | d17 | air |  |
| 18 | 48.422 | 3 | 1.51454 / 54.7 | element 10 |
| 19 | 468.711 | 2.05 | air |  |
| 20 | -31.838 | 1.5 | 1.804 / 46.6 | element 11 |
| 21 | 56.984 | 4 | 1.76182 / 26.5 | element 12 |
| 22 | -104.439 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | lens table of Example 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 48.56 | mm | 0.194 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 210 | mm | 0.84 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 289.99 | mm | 1.16 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
