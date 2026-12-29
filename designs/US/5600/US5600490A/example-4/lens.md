# Zoom projection lens, 13 elements, 160.07 to 320.14 mm, f/4.4 to 5.1

- lens: US5600490A/example-4
- source: US5600490A
- example: Example 4, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 160.07 to 320.14
- f_number: 4.4 to 5.1
- half_field_deg: 17.3 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens for projecting video
image". It has 13 elements with spherical surfaces only. The focal length is 160.07 to 320.14 mm at
f/4.4 to 5.1, with a half field of 17.3 to 8.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 160.07 | 4.4 | 17.3 | 5.92 | 67.18 | 2 | 14.155649 |
| 2 | 224.1 | not given | not given | 15.88 | 39.39 | 19.83 | 14.164134 |
| 3 | 320.14 | 5.1 | 8.8 | 23.92 | 7.59 | 43.6 | 14.153634 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.67 | 3.9 | 1.69895 / 30.1 | element 1 |
| 2 | 48.462 | 17.31 | 1.62299 / 58.2 | element 2 |
| 3 | -1877.813 | 0.2 | air |  |
| 4 | 129.718 | 3.13 | 1.51633 / 64.2 | element 3 |
| 5 | 161.612 | d5 | air |  |
| 6 | -289.221 | 2.6 | 1.51742 / 52.4 | element 4 |
| 7 | 58.173 | 9.23 | air |  |
| 8 | -126.849 | 2.4 | 1.70154 / 41.2 | element 5 |
| 9 | 44.53 | 5.7 | 1.84666 / 23.8 | element 6 |
| 10 | 92.461 | 6.1 | air |  |
| 11 | 139.267 | 4.24 | 1.84666 / 23.8 | element 7 |
| 12 | 933.78 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 122.458 | 9.75 | 1.72 / 50.3 | element 8 |
| 15 | -92.767 | 0.39 | air |  |
| 16 | -84.927 | 2.9 | 1.62004 / 36.3 | element 9 |
| 17 | -164.008 | 14.01 | air |  |
| 18 | -104.108 | 3.2 | 1.67267 / 32.1 | element 10 |
| 19 | 123.108 | 1.63 | air |  |
| 20 | 222.287 | 8.03 | 1.618 / 63.4 | element 11 |
| 21 | -119.459 | 0.2 | air |  |
| 22 | -527.693 | 4.11 | 1.6968 / 55.5 | element 12 |
| 23 | -192.612 | d23 | air |  |
| 24 | infinity | 201.5 | air |  |
| 25 | 140.077 | 13.5 | 1.51633 / 64.2 | element 13 |
| 26 | 96193.094 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 160.07 | mm | 0.64 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 224.1 | mm | 0.896 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 320.14 | mm | 1.28 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
