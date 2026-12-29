# Telephoto lens, 14 elements, 36.028 mm

- lens: US5191476A/embodiment-6
- source: US5191476A
- example: Embodiment 6, in text.md
- type: telephoto lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.028
- f_number: not given
- half_field_deg: 2.22
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Great relative aperture zoom lens". It has 14
elements with spherical surfaces only. The focal length is 36.028 mm, with a half field of 2.22
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 2.22 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.026 | 2.5 | 1.86074 / 23 | element 1 |
| 2 | 56.167 | 8 | 1.5168 / 64.1 | element 2 |
| 3 | 856.519 | 0.1 | air |  |
| 4 | 47.298 | 6.8 | 1.60311 / 60.6 | element 3 |
| 5 | 256.673 | 0.9353 | air |  |
| 6 | -493.392 | 2 | 1.6968 / 55.6 | element 4 |
| 7 | 19.765 | 6.5 | air |  |
| 8 | -73.976 | 3.5 | 1.69911 / 27.8 | element 5 |
| 9 | -32.755 | 2 | air |  |
| 10 | -22.259 | 1.8 | 1.79668 / 45.4 | element 6 |
| 11 | -117.348 | 0.1 | air |  |
| 12 | 51.581 | 8 | 1.69911 / 27.8 | element 7 |
| 13 | -25.391 | 1.8 | 1.84042 / 43.3 | element 8 |
| 14 | 270.537 | 17.6849 | air |  |
| 15 | 96.752 | 5.8 | 1.4645 / 65.8 | element 9 |
| 16 | -56.649 | 0.2 | air |  |
| 17 | 35.498 | 12 | 1.51823 / 58.9 | element 10 |
| 18 | -31.779 | 2 | 1.86074 / 23 | element 11 |
| 19 | -205.042 | 21.848 | air |  |
| 20 | 46.604 | 6.5 | 1.79631 / 40.9 | element 12 |
| 21 | -64.806 | 0.1 | air |  |
| 22 | 54.365 | 3.8 | 1.51823 / 58.9 | element 13 |
| 23 | -458.484 | 2.6 | air |  |
| 24 | -39.139 | 2 | 1.90265 / 35.7 | element 14 |
| 25 | 60.351 | 38.958034 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.0279 | mm | 0.144 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 38.9564 | mm | 0.156 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 14, 19 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
