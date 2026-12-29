# Zoom lens, 13 elements, 21 to 35 mm, f/2.8

- lens: US5386320A/embodiment-1
- source: US5386320A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 21 to 35
- f_number: 2.8
- half_field_deg: 46.9 to 32.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide angle zoom lens system". It has 13
elements with spherical surfaces only. The focal length is 21 to 35 mm at f/2.8, with a half field
of 46.9 to 32.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d26 |
|---|---|---|---|---|---|---|
| 1 | 21 | 2.8 | 46.9 | 1.688 | 21.752 | 36.988664 |
| 2 | 27.1 | 2.8 | 39.45 | 3.97 | 10.126 | 44.580935 |
| 3 | 35 | 2.8 | 32.15 | 2.073 | 4.533 | 53.96169 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.4444 | 3.8 | 1.883 / 40.78 | element 1 |
| 2 | 180.1639 | 0.1 | air |  |
| 3 | 46.6046 | 1.7 | 1.7865 / 50 | element 2 |
| 4 | 19.8283 | 7.0361 | air |  |
| 5 | 46.5702 | 1.7 | 1.863 / 41.53 | element 3 |
| 6 | 20.952 | 2.313 | air |  |
| 7 | 25.0733 | 2.4115 | 1.56907 / 71.3 | element 4 |
| 8 | 33.293 | d8 | air |  |
| 9 | 66.386 | 1.7 | 1.6968 / 56.49 | element 5 |
| 10 | 32.0205 | 3.2307 | air |  |
| 11 | -1267.2628 | 1.7 | 1.755 / 52.33 | element 6 |
| 12 | 78.0329 | 1.7763 | air |  |
| 13 | 34.5004 | 6.1221 | 1.74 / 28.29 | element 7 |
| 14 | 170.7882 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 120.5823 | 3.2337 | 1.6583 / 57.33 | element 8 |
| 17 | -56.8606 | 0.1 | air |  |
| 18 | 24.0524 | 8.4569 | 1.58313 / 59.36 | element 9 |
| 19 | -485.3604 | 1.7654 | air |  |
| 20 | -62.6992 | 10.2366 | 1.874 / 35.26 | element 10 |
| 21 | 27.4026 | 1.5978 | air |  |
| 22 | 107.1156 | 3.39 | 1.603 / 65.48 | element 11 |
| 23 | -31.7322 | 0.1 | air |  |
| 24 | 245.6256 | 5.0149 | 1.60311 / 60.7 | element 12 |
| 25 | -18.1913 | 1.2 | 1.834 / 37.16 | element 13 |
| 26 | -41.4847 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21 | mm | 0.084 | printed | lens table of Embodiment 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 46.9 deg, position 1 | 21.6 | mm | 0.432 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 27.1 | mm | 0.108 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 35 | mm | 0.14 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
