# Zoom lens, 16 elements, 36 to 131 mm, f/4

- lens: US4705363A/lens-data-2
- source: US4705363A
- example: Lens Data 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 36 to 131
- f_number: 4
- half_field_deg: 31 to 9.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Aberrational deterioration prevented zoom
lens". It has 16 elements with spherical surfaces only. The focal length is 36 to 131 mm at f/4,
with a half field of 31 to 9.38 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d25 | d26 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 4 | 31 | 1.251 | 25.8496 | 4.1221 | 1.3912 | 4.2 | 45.476028 |
| 2 | 70 | 4 | not given | 15.693 | 11.4076 | 4.4405 | 0.7147 | 19 | 45.442886 |
| 3 | 102 | 4 | not given | 22.416 | 4.6846 | 3.62 | 8.2583 | 19 | 45.419865 |
| 4 | 131 | 4 | 9.38 | 26.151 | 0.9496 | 1.8277 | 13.7856 | 19 | 45.400038 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.85 | 2.5 | 1.80518 / 25.4 | element 1 |
| 2 | 54.67 | 9.3 | 1.65844 / 50.9 | element 2 |
| 3 | -2123.39 | 0.12 | air |  |
| 4 | 56.28 | 5.97 | 1.6968 / 55.5 | element 3 |
| 5 | 270.49 | d5 | air |  |
| 6 | 214.21 | 1.5 | 1.883 / 40.8 | element 4 |
| 7 | 21.3 | 5.58 | air |  |
| 8 | -59.61 | 1.2 | 1.883 / 40.8 | element 5 |
| 9 | 73.22 | 2.32 | air |  |
| 10 | 44.56 | 4.54 | 1.84666 / 23.9 | element 6 |
| 11 | -41.57 | 1.81 | air |  |
| 12 | -32.13 | 1.05 | 1.834 / 37.2 | element 7 |
| 13 | -177.59 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 130.36 | 2.45 | 1.65844 / 50.9 | element 8 |
| 16 | -224.31 | 0.12 | air |  |
| 17 | 60.43 | 2.45 | 1.65844 / 50.9 | element 9 |
| 18 | 145.24 | 0.12 | air |  |
| 19 | 39.25 | 2.26 | 1.72342 / 38 | element 10 |
| 20 | 89.12 | 0.12 | air |  |
| 21 | 25.86 | 7.44 | 1.51742 / 52.4 | element 11 |
| 22 | -247.59 | 5.9 | 1.84666 / 23.9 | element 12 |
| 23 | 19.58 | 4.92 | air |  |
| 24 | 143.91 | 3.32 | 1.67003 / 47.3 | element 13 |
| 25 | -48.33 | d25 | air |  |
| 26 | infinity | d26 | air |  |
| 27 | -52.38 | 1.4 | 1.7725 / 49.6 | element 14 |
| 28 | 486.72 | 2.48 | 1.51742 / 52.4 | element 15 |
| 29 | -332.31 | 2.45 | air |  |
| 30 | 128.7 | 4.83 | 1.62299 / 58.2 | element 16 |
| 31 | -53.21 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.5 | printed | lens table of Lens Data 2 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.5 | printed | lens table of Lens Data 2 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.5 | printed | lens table of Lens Data 2 in text.md |
| f_4 | focal length | position 4 | 131 | mm | 0.524 | printed | lens table of Lens Data 2 in text.md |

## Printed but not compared

- Diameter of the stop, surface 14: 17.32, 20.26, 22.27 and 24.37. Surface 26 is a second stop with
  a fixed diameter of 17.42.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
