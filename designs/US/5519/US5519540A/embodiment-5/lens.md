# Telephoto lens, 9 elements, 105 mm, f/2.84

- lens: US5519540A/embodiment-5
- source: US5519540A
- example: Embodiment 5, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 105
- f_number: 2.84
- half_field_deg: 8.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Taking lens for underwater camera". It has 9
elements with spherical surfaces only. The focal length is 105 mm at f/2.84, with a half field of
8.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 10 | 1.5168 / 64.1 |  |
| 2 | infinity | 50.807 | air |  |
| 3 | 89.823 | 5 | 1.6935 / 53.7 | element 1 |
| 4 | -707.62 | 0.7 | air |  |
| 5 | 34.111 | 6 | 1.6935 / 53.7 | element 2 |
| 6 | 88.402 | 1.9 | air |  |
| 7 | 213.408 | 1.8 | 1.69895 / 30 | element 3 |
| 8 | 29.951 | 26.1738 | air |  |
| 9 | -31.034 | 1.8 | 1.61293 / 37 | element 4 |
| 10 | -1000 | 7 | 1.79668 / 45.4 | element 5 |
| 11 | -40.625 | 0.5 | air |  |
| 12 | 146.003 | 4.5 | 1.6935 / 53.7 | element 6 |
| 13 | -148.202 | 3.2798 | air |  |
| 14 | 240.705 | 4 | 1.69895 / 30 | element 7 |
| 15 | -71.725 | 6.3 | air |  |
| 16 | -52.83 | 2 | 1.80454 / 39.6 | element 8 |
| 17 | 44.789 | 6.8 | air |  |
| 18 | 46.213 | 5 | 1.57501 / 41.4 | element 9 |
| 19 | 395.564 | 40.648533 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 105 | mm | 0.42 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 40.653 | mm | 0.163 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 2, 8, 13 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
