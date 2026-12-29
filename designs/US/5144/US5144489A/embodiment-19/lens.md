# Zoom lens, 10 elements, 32.959 to 82.461 mm, f/4.5 to 11.2

- lens: US5144489A/embodiment-19
- source: US5144489A
- example: Embodiment 19, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 32.959 to 82.461
- f_number: 4.5 to 11.2
- half_field_deg: 33.1 to 14.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact wide-angle zoom lens". It has 10 elements
with spherical surfaces only. The focal length is 32.959 to 82.461 mm at f/4.5 to 11.2, with a half
field of 33.1 to 14.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.99 behind surface 10, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d18 |
|---|---|---|---|---|---|
| 1 | 32.9592 | 4.5 | 33.1 | 11.1361 | 5.895044 |
| 2 | 50.0023 | not given | not given | 5.6081 | 22.040469 |
| 3 | 82.4608 | 11.2 | 14.8 | 1.4001 | 52.789724 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.96 | 2.5 | 1.5186 / 69.9 | element 1 |
| 2 | 56.121 | 1.8 | air |  |
| 3 | -19.191 | 1.6 | 1.78797 / 47.5 | element 2 |
| 4 | 212.707 | 2 | air |  |
| 5 | -47.795 | 1.1 | 1.77279 / 49.4 | element 3 |
| 6 | 12.353 | 3.2 | 1.717 / 48.1 | element 4 |
| 7 | -23.658 | 0.2 | air |  |
| 8 | 24.957 | 3.6 | 1.53996 / 59.7 | element 5 |
| 9 | -9.916 | 1.1 | 1.80384 / 33.9 | element 6 |
| 10 | -16.667 | 1.98 | air |  |
| 11 | -79.944 | 1.1 | 1.53172 / 49 | element 7 |
| 12 | -38.463 | d12 | air |  |
| 13 | -54.569 | 3.3 | 1.7495 / 35.2 | element 8 |
| 14 | -16.852 | 1.2 | air |  |
| 15 | -17.724 | 1 | 1.86994 / 39.8 | element 9 |
| 16 | -279.144 | 5.7 | air |  |
| 17 | -11.679 | 1.2 | 1.62041 / 60.1 | element 10 |
| 18 | -26.8 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32.9592 | mm | 0.132 | printed | lens table of Embodiment 19 in text.md |
| f_2 | focal length | position 2 | 50.0023 | mm | 0.2 | printed | lens table of Embodiment 19 in text.md |
| f_3 | focal length | position 3 | 82.4608 | mm | 0.33 | printed | lens table of Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies between the front and the rear part of the first lens
  group.
