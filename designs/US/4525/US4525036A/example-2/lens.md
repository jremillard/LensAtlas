# Zoom lens, 14 elements, 1 to 5.95 mm, f/1.45

- lens: US4525036A/example-2
- source: US4525036A
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.95
- f_number: 1.45
- half_field_deg: 26 to 4.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tokyo Shibaura Denki Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements
with spherical surfaces only. The focal length is 1 to 5.95 mm at f/1.45, with a half field of 26 to
4.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 12, at the distance s12 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | s12 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.45 | 26 | 0.112 | 3.008 | 0.391 | 0.276 | 0.040084 |
| 2 | 2.848 | 1.45 | not given | 2.066 | 0.771 | 0.674 | 0.559 | 0.040685 |
| 3 | 5.95 | 1.45 | 4.7 | 2.9 | 0.263 | 0.348 | 0.233 | 0.042474 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.064 | 0.23 | 1.80518 / 25.4 | element 1 |
| 2 | 4.384 | 0.888 | 1.51633 / 64.1 | element 2 |
| 3 | -10.574 | 0.008 | air |  |
| 4 | 3.836 | 0.532 | 1.62299 / 58.2 | element 3 |
| 5 | 16.727 | d5 | air |  |
| 6 | 15.333 | 0.106 | 1.7725 / 49.6 | element 4 |
| 7 | 1.61 | 0.39 | air |  |
| 8 | -2.076 | 0.097 | 1.6968 / 55.5 | element 5 |
| 9 | 1.933 | 0.293 | 1.84666 / 23.9 | element 6 |
| 10 | -116.818 | d10 | air |  |
| 11 | -2.371 | 0.097 | 1.6968 / 55.5 | element 7 |
| 12 | -21.393 | d12 | air |  |
| 13 | 14.181 | 0.408 | 1.6968 / 55.5 | element 8 |
| 14 | -2.342 | 0.097 | air |  |
| 15 | 3.211 | 0.328 | 1.60311 / 60.7 | element 9 |
| 16 | -11.824 | 0.17 | air |  |
| 17 | -2.411 | 0.113 | 1.80518 / 25.4 | element 10 |
| 18 | -5.26 | 0.012 | air |  |
| 19 | 1.776 | 0.488 | 1.60311 / 60.7 | element 11 |
| 20 | -41.262 | 0.876 | air |  |
| 21 | -23.017 | 0.071 | 1.80518 / 25.4 | element 12 |
| 22 | 0.986 | 0.484 | air |  |
| 23 | 10.254 | 0.177 | 1.51633 / 64.1 | element 13 |
| 24 | -2.493 | 0.012 | air |  |
| 25 | 1.32 | 0.417 | 1.51633 / 64.1 | element 14 |
| 26 | -5.847 | 0.674 | air |  |
| 27 | infinity | 0.532 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 2.848 | mm | 0.0114 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 5.95 | mm | 0.0238 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
