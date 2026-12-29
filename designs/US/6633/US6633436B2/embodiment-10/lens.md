# Zoom projection lens, 12 elements, 33.19 to 43.14 mm, f/1.7 to 2

- lens: US6633436B2/embodiment-10
- source: US6633436B2
- example: Embodiment 10, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 33.19 to 43.14
- f_number: 1.7 to 2
- half_field_deg: 25.8 to 20.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Optical system, projection optical
system, image projection apparatus having it, and image pickup apparatus". It has 12 elements with
spherical surfaces only. The focal length is 33.19 to 43.14 mm at f/1.7 to 2, with a half field of
25.8 to 20.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 | d15 | d17 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 33.19 | 1.7 | 25.8 | 13.16 | 5.34 | 9.13 | 8.96 | 0.96 | 0.984111 |
| 2 | 38.02 | not given | not given | 7.64 | 3.36 | 11.43 | 8.64 | 6.48 | 0.987301 |
| 3 | 43.14 | 2 | 20.4 | 3.48 | 0.97 | 14.25 | 8.22 | 10.64 | 0.984227 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.157 | 5.58 | 1.65844 / 50.9 | element 1 |
| 2 | -358.099 | 0.19 | air |  |
| 3 | 90.704 | 2.2 | 1.60311 / 60.6 | element 2 |
| 4 | 27.248 | 10.73 | air |  |
| 5 | -55.302 | 1.7 | 1.51633 / 64.1 | element 3 |
| 6 | 79.866 | 5.12 | air |  |
| 7 | 118.279 | 2.33 | 1.834 / 37.2 | element 4 |
| 8 | 1135.971 | d8 | air |  |
| 9 | 89.78 | 3.9 | 1.834 / 37.2 | element 5 |
| 10 | -68.809 | 1.18 | air |  |
| 11 | -39.73 | 1.3 | 1.69895 / 30.1 | element 6 |
| 12 | -8466.357 | d12 | air |  |
| 13 | 54.067 | 5.15 | 1.6968 / 55.5 | element 7 |
| 14 | -67.922 | 3.54 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 45.413 | 1.1 | 1.51633 / 64.1 | element 8 |
| 17 | 24.513 | d17 | air |  |
| 18 | -17.844 | 1.5 | 1.76182 / 26.5 | element 9 |
| 19 | 169.94 | 8.24 | 1.51633 / 64.1 | element 10 |
| 20 | -24.607 | 0.19 | air |  |
| 21 | -107.661 | 5.47 | 1.6968 / 55.5 | element 11 |
| 22 | -34.76 | d22 | air |  |
| 23 | 57.17 | 6.63 | 1.7859 / 44.2 | element 12 |
| 24 | -341.017 | 15 | air |  |
| 25 | infinity | 32 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33.19 | mm | 0.133 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 38.02 | mm | 0.152 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 43.14 | mm | 0.173 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
