# Zoom lens, 9 elements, 36 to 68 mm, f/3.62 to 5.63

- lens: US5668668A/embodiment-17
- source: US5668668A
- example: Embodiment 17, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.62 to 5.63
- half_field_deg: 32.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with five lens groups". It has 9
elements with spherical surfaces only. The focal length is 36 to 68 mm at f/3.62 to 5.63, with a
half field of 32.56 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d18 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.62 | 32.565 | 27.81068 | 9.12937 | 44.776155 |
| 2 | 50 | 4.5 | not given | 12.47948 | 13.42177 | 55.81934 |
| 3 | 68 | 5.63 | not given | 2.00008 | 9.64957 | 70.062637 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.1721 | 1.7 | 1.7481 / 52.3 | element 1 |
| 2 | 18.7358 | 9 | air |  |
| 3 | -1028.3813 | 1.2 | 1.7481 / 52.3 | element 2 |
| 4 | 58.6589 | 0.5 | air |  |
| 5 | 28.5391 | 3.6 | 1.79504 / 28.6 | element 3 |
| 6 | 61.5275 | d6 | air |  |
| 7 | 34.2399 | 4 | 1.6516 / 58.5 | element 4 |
| 8 | -23.8972 | 1 | 1.60342 / 38 | element 5 |
| 9 | 300.7253 | 1 | air |  |
| 10 | 18.1228 | 1 | 1.75692 / 31.6 | element 6 |
| 11 | 15.5482 | d11 | air |  |
| 12 | infinity | 0.2 | air | stop |
| 13 | 18.7977 | 4 | 1.7495 / 35.2 | element 7 |
| 14 | 45.2035 | 1.5 | air |  |
| 15 | -292.0245 | 6 | 1.72825 / 28.3 | element 8 |
| 16 | 18.1901 | 2 | air |  |
| 17 | 40.3435 | 4.5 | 1.717 / 48 | element 9 |
| 18 | -63.6092 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 17 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 17 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
