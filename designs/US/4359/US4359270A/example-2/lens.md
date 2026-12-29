# Zoom lens, 12 elements, 36 to 132 mm, f/4.1

- lens: US4359270A/example-2
- source: US4359270A
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 36 to 132
- f_number: 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements
with spherical surfaces only. The focal length is 36 to 132 mm at f/4.1. The table gives 5
positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 4.1 | not given | 1.38 | 34.36 | 5.97 | 40.448479 |
| 2 | 50 | 4.1 | not given | 13.43 | 26.13 | 2.89 | 45.504351 |
| 3 | 80 | 4.1 | not given | 26.99 | 15.14 | 0.53 | 54.274622 |
| 4 | 100 | 4.1 | not given | 35.77 | 10.77 | 0.46 | 55.158619 |
| 5 | 132 | 4.1 | not given | 47.01 | 4.29 | 1.19 | 52.36596 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.78 | 1.8 | 1.84666 / 23.9 | element 1 |
| 2 | 68.597 | 8.24 | 1.618 / 63.4 | element 2 |
| 3 | 435.054 | 0.1 | air |  |
| 4 | 77.697 | 6.13 | 1.67 / 57.3 | element 3 |
| 5 | 344.587 | d5 | air |  |
| 6 | 850.409 | 1.11 | 1.741 / 52.7 | element 4 |
| 7 | 20.382 | 6.23 | air |  |
| 8 | -106.775 | 1 | 1.64328 / 47.9 | element 5 |
| 9 | 49.71 | 2.13 | air |  |
| 10 | 35.2 | 3.31 | 1.84666 / 23.9 | element 6 |
| 11 | 127.275 | d11 | air |  |
| 12 | 98.5 | 2.15 | 1.7725 / 49.6 | element 7 |
| 13 | -208.36 | d13 | air |  |
| 14 | 20.253 | 6.6 | 1.54072 / 47.2 | element 8 |
| 15 | -46.218 | 1.21 | 1.80518 / 25.4 | element 9 |
| 16 | 61.36 | 12.69 | air |  |
| 17 | 55.409 | 2.1 | 1.84666 / 23.9 | element 10 |
| 18 | 25.647 | 5.55 | 1.66446 / 35.8 | element 11 |
| 19 | -28.799 | 3.39 | air |  |
| 20 | -16.827 | 1.2 | 1.883 / 40.8 | element 12 |
| 21 | -43.089 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 80 | mm | 0.32 | printed | lens table of Example 2 in text.md |
| f_4 | focal length | position 4 | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| f_5 | focal length | position 5 | 132 | mm | 0.528 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
