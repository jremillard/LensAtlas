# Zoom lens, 13 elements, 72.1 mm, f/4.1

- lens: US4468098A/example-1
- source: US4468098A
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.1
- f_number: 4.1
- half_field_deg: 17.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact telephoto zoom lens
system". It has 13 elements with spherical surfaces only. The focal length is 72.1 mm at f/4.1, with
a half field of 17.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122 | 4.5 | 1.48749 / 70.1 | element 1 |
| 2 | 946 | 0.15 | air |  |
| 3 | 63.385 | 2.7 | 1.80518 / 25.4 | element 2 |
| 4 | 44.014 | 9.3 | 1.48749 / 70.1 | element 3 |
| 5 | -1800 | 1.83 | air |  |
| 6 | 455 | 1.6 | 1.7725 / 49.7 | element 4 |
| 7 | 37.63 | 4.8 | air |  |
| 8 | -40.196 | 1.5 | 1.72916 / 54.7 | element 5 |
| 9 | 40.196 | 4.5 | 1.80518 / 25.4 | element 6 |
| 10 | -173.534 | 32.97 | air |  |
| 11 | 139 | 5.8 | 1.56873 / 63.2 | element 7 |
| 12 | -34.964 | 1.7 | 1.80518 / 25.4 | element 8 |
| 13 | -62.13 | 16.2 | air |  |
| 14 | 32.54 | 4.7 | 1.56873 / 63.2 | element 9 |
| 15 | 413.302 | 2 | air |  |
| 16 | -175.741 | 2.3 | 1.80518 / 25.4 | element 10 |
| 17 | 1889.365 | 36.82 | air |  |
| 18 | 45.225 | 3.4 | 1.7552 / 27.5 | element 11 |
| 19 | 135 | 4.7 | air |  |
| 20 | -24.47 | 1.7 | 1.834 / 37.2 | element 12 |
| 21 | 73.4 | 0.25 | air |  |
| 22 | 53.55 | 5.8 | 1.58921 / 41.1 | element 13 |
| 23 | -45.225 | 42.808147 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.1 | mm | 0.288 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 42.74 | mm | 0.171 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 10, 13 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
