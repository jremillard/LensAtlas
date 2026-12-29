# Zoom lens, 13 elements, 29 to 82 mm, f/4.3

- lens: US4705363A/lens-data-1
- source: US4705363A
- example: Lens Data 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 29 to 82
- f_number: 4.3
- half_field_deg: 36.73 to 14.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Aberrational deterioration prevented zoom
lens". It has 13 elements with spherical surfaces only. The focal length is 29 to 82 mm at f/4.3,
with a half field of 36.73 to 14.78 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d22 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 4.3 | 36.725 | 42.9738 | 0.5714 | 3.1 | 36.501503 |
| 2 | 50 | 4.3 | not given | 15.6183 | 7.9314 | 10.7935 | 36.498813 |
| 3 | 70 | 4.3 | not given | 4.8063 | 10.5179 | 22.558 | 36.497355 |
| 4 | 82 | 4.3 | 14.78 | 0.8339 | 19.1714 | 22.558 | 36.496903 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132 | 5.11 | 1.58913 / 61 | element 1 |
| 2 | 624968 | 0.15 | air |  |
| 3 | 75.02 | 1.93 | 1.804 / 46.6 | element 2 |
| 4 | 22.43 | 8.73 | air |  |
| 5 | 307.82 | 5.44 | 1.63636 / 35.4 | element 3 |
| 6 | -60.71 | 0.5 | air |  |
| 7 | -52.81 | 1.41 | 1.816 / 46.6 | element 4 |
| 8 | 91.68 | 1.83 | air |  |
| 9 | 37.72 | 2.96 | 1.84666 / 23.9 | element 5 |
| 10 | 68.46 | d10 | air |  |
| 11 | 49.93 | 3.6 | 1.6516 / 58.6 | element 6 |
| 12 | -596.25 | 1.94 | air |  |
| 13 | infinity | 0.5 | air | stop |
| 14 | 27.79 | 3.88 | 1.6516 / 58.6 | element 7 |
| 15 | 75.08 | 0.15 | air |  |
| 16 | 27.17 | 4.03 | 1.6516 / 58.6 | element 8 |
| 17 | 79.63 | 1.17 | air |  |
| 18 | -4531.89 | 3.42 | 1.84666 / 23.9 | element 9 |
| 19 | -90.47 | 1.5 | 1.80518 / 25.4 | element 10 |
| 20 | 17.28 | 3.09 | air |  |
| 21 | 109.23 | 3.3 | 1.7495 / 35.3 | element 11 |
| 22 | -53.17 | d22 | air |  |
| 23 | infinity | d23 | air |  |
| 24 | -45.6 | 1.3 | 1.816 / 46.6 | element 12 |
| 25 | -673.74 | 4.03 | 1.58144 / 40.7 | element 13 |
| 26 | -37.43 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Lens Data 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Lens Data 1 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Lens Data 1 in text.md |
| f_4 | focal length | position 4 | 82 | mm | 0.328 | printed | lens table of Lens Data 1 in text.md |

## Printed but not compared

- The diameter of the stop, surface 13, at the four positions: 14.946, 19.361, 23.864 and 26.810.
  Surface 23 is a fixed flare stop with a diameter of 15.0.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
