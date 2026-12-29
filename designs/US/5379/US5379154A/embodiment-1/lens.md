# Zoom lens, 12 elements, 39 to 102 mm, f/4.08 to 8.05

- lens: US5379154A/embodiment-1
- source: US5379154A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 102
- f_number: 4.08 to 8.05
- half_field_deg: 28.6 to 11.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "High variable power ratio zoom lens". It has 12
elements with spherical surfaces only. The focal length is 39 to 102 mm at f/4.08 to 8.05, with a
half field of 28.6 to 11.66 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 | d23 |
|---|---|---|---|---|---|---|
| 1 | 38.9998 | 4.08 | 28.6 | 3.2347 | 15.0298 | 8.973618 |
| 2 | 69.9996 | not given | not given | 10.3035 | 7.2691 | 31.087808 |
| 3 | 101.9998 | 8.05 | 11.66 | 17.0677 | 3.1954 | 48.896995 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -114.155 | 1.5 | 1.80384 / 33.9 | element 1 |
| 2 | 34.074 | 1 | air |  |
| 3 | 34.383 | 5.3 | 1.6172 / 54 | element 2 |
| 4 | -45.27 | 0.1 | air |  |
| 5 | 30.065 | 2.6 | 1.62041 / 60.1 | element 3 |
| 6 | 73.586 | d6 | air |  |
| 7 | -22.875 | 1.1 | 1.80411 / 46.5 | element 4 |
| 8 | 13.576 | 3.1 | 1.74 / 28.2 | element 5 |
| 9 | -88.72 | 0.8 | air |  |
| 10 | -491.918 | 2 | 1.5168 / 64.1 | element 6 |
| 11 | -19.079 | 2 | air |  |
| 12 | infinity | 2 | air | stop |
| 13 | -14.37 | 5.7 | 1.5186 / 69.9 | element 7 |
| 14 | -9.069 | 1.4 | 1.86074 / 23 | element 8 |
| 15 | -13.774 | 0.1 | air |  |
| 16 | 70.726 | 2.7 | 1.5186 / 69.9 | element 9 |
| 17 | -26.349 | d17 | air |  |
| 18 | -47.072 | 3.4 | 1.7552 / 27.6 | element 10 |
| 19 | -18.922 | 2.2 | air |  |
| 20 | -17.796 | 1.3 | 1.84042 / 43.3 | element 11 |
| 21 | -124.763 | 4 | air |  |
| 22 | -16.876 | 1.4 | 1.6968 / 55.6 | element 12 |
| 23 | -46.779 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9998 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 69.9996 | mm | 0.28 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 101.9998 | mm | 0.408 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
