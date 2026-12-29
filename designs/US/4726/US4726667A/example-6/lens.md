# Zoom lens, 13 elements, 28.8 to 82 mm, f/4

- lens: US4726667A/example-6
- source: US4726667A
- example: Example 6, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Focusing method in optical lens
system with variable focal length". It has 13 elements with spherical surfaces only. The focal
length is 28.8 to 82 mm at f/4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4 | not given | 42.72 | 3.16 | 17.69 | 36.928575 |
| 2 | 52 | 4 | not given | 13.97 | 8.59 | 11.69 | 51.493581 |
| 3 | 82 | 4 | not given | 2.07 | 16.5 | 6.69 | 65.334559 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 358.042 | 3.37 | 1.6779 / 55.3 | element 1 |
| 2 | -1273.88 | 0.1 | air |  |
| 3 | 141.158 | 1.97 | 1.883 / 40.8 | element 2 |
| 4 | 31.662 | 7.32 | air |  |
| 5 | -838.421 | 1.94 | 1.48749 / 70.1 | element 3 |
| 6 | 26.583 | 5.85 | 1.80518 / 25.4 | element 4 |
| 7 | 49.448 | d7 | air |  |
| 8 | 52.059 | 3.89 | 1.6779 / 55.3 | element 5 |
| 9 | -124.768 | 0.1 | air |  |
| 10 | 37.228 | 6.95 | 1.72916 / 54.7 | element 6 |
| 11 | -30.945 | 1.77 | 1.80518 / 25.4 | element 7 |
| 12 | 785.392 | d12 | air |  |
| 13 | -50.586 | 2.33 | 1.76182 / 26.6 | element 8 |
| 14 | -22.313 | 1.4 | 1.51633 / 64.1 | element 9 |
| 15 | 58.77 | 0.78 | air |  |
| 16 | -253.865 | 1.22 | 1.79952 / 42.2 | element 10 |
| 17 | 99.861 | d17 | air |  |
| 18 | 96.26 | 8.08 | 1.56873 / 63.1 | element 11 |
| 19 | -15.752 | 1.49 | 1.834 / 37.2 | element 12 |
| 20 | -42.978 | 0.1 | air |  |
| 21 | -1556.06 | 2.5 | 1.834 / 37.2 | element 13 |
| 22 | -94.118 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 52 | mm | 0.208 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 82 | mm | 0.328 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
