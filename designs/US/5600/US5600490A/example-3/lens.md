# Zoom projection lens, 13 elements, 160.08 to 320.19 mm, f/4.4 to 5.1

- lens: US5600490A/example-3
- source: US5600490A
- example: Example 3, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 160.08 to 320.19
- f_number: 4.4 to 5.1
- half_field_deg: 17.3 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens for projecting video
image". It has 13 elements with spherical surfaces only. The focal length is 160.08 to 320.19 mm at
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
| 1 | 160.08 | 4.4 | 17.3 | 5.78 | 66.38 | 2 | 14.097964 |
| 2 | 224.22 | not given | not given | 16.29 | 39.12 | 18.75 | 13.658413 |
| 3 | 320.19 | 5.1 | 8.8 | 24.32 | 7.4 | 42.44 | 13.818822 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.248 | 3.9 | 1.69895 / 30.1 | element 1 |
| 2 | 48.948 | 17.2 | 1.62299 / 58.2 | element 2 |
| 3 | -2309.665 | 0.2 | air |  |
| 4 | 135.823 | 3.5 | 1.51633 / 64.2 | element 3 |
| 5 | 172.599 | d5 | air |  |
| 6 | -314.523 | 2.6 | 1.51742 / 52.4 | element 4 |
| 7 | 59.396 | 9.2 | air |  |
| 8 | -123.252 | 2.4 | 1.70154 / 41.2 | element 5 |
| 9 | 44.224 | 6.65 | 1.84666 / 23.8 | element 6 |
| 10 | 87.87 | 5.95 | air |  |
| 11 | 132.016 | 4.5 | 1.84666 / 23.8 | element 7 |
| 12 | 910.264 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 120.444 | 9.85 | 1.72 / 50.3 | element 8 |
| 15 | -88.869 | 0.3 | air |  |
| 16 | -83.335 | 2.9 | 1.62004 / 36.3 | element 9 |
| 17 | -169.996 | 13.75 | air |  |
| 18 | -100.065 | 3.2 | 1.6727 / 32.1 | element 10 |
| 19 | 122.33 | 1.63 | air |  |
| 20 | 219.947 | 8.1 | 1.60311 / 60.7 | element 11 |
| 21 | -118.258 | 0.2 | air |  |
| 22 | -597.368 | 4.3 | 1.6968 / 55.5 | element 12 |
| 23 | -187.434 | d23 | air |  |
| 24 | infinity | 201.5 | air |  |
| 25 | 140.077 | 13.5 | 1.51633 / 64.2 | element 13 |
| 26 | 96193.094 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 160.08 | mm | 0.64 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 224.22 | mm | 0.897 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 320.19 | mm | 1.28 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
