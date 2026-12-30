# Zoom projection lens, 7 elements, 80 to 120 mm, f/5.6 to 6.74

- lens: US5278698A/embodiment-15
- source: US5278698A
- example: Embodiment 15, in text.md
- type: zoom projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 80 to 120
- f_number: 5.6 to 6.74
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Magnifying projecting
lens". It has 7 elements with spherical surfaces only. The focal length is 80 to 120 mm at f/5.6 to
6.74. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 84.994 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 |
|---|---|---|---|---|---|
| 1 | 80 | 5.6 | not given | 100 | 170.218065 |
| 2 | 120 | 6.74 | not given | 47.006 | 213.814212 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -158.854 | 3 | 1.65844 / 50.9 | element 1 |
| 2 | 111.64 | 39.09 | air |  |
| 3 | -100.78 | 3 | 1.65844 / 50.9 | element 2 |
| 4 | 165.851 | 7 | air |  |
| 5 | 217.936 | 5.113 | 1.62004 / 36.3 | element 3 |
| 6 | -93.455 | d6 | air |  |
| 7 | 141.49 | 4.6 | 1.51633 / 64.1 | element 4 |
| 8 | -273.475 | 0 | air |  |
| 9 | 43.095 | 5.431 | 1.62004 / 36.3 | element 5 |
| 10 | 131.474 | 10.073 | air |  |
| 11 | 592.878 | 2.5 | 1.80518 / 25.4 | element 6 |
| 12 | 42.934 | 8 | air |  |
| 13 | 120.86 | 7.5 | 1.51633 / 64.1 | element 7 |
| 14 | -124.655 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80 | mm | 0.32 | printed | lens table of Embodiment 15 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 170.135 | mm | 0.681 | printed | lens table of Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 120 | mm | 0.48 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
