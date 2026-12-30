# Telephoto lens, 8 elements, 100 mm, f/2.8

- lens: US4348084A/example-6
- source: US4348084A
- example: Example 6, in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 3.09
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Tele-photographic lens of large aperture
ratio". It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a
half field of 3.09 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.09 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.98 | 5.39 | 1.497 / 81.6 | element 1 |
| 2 | -166.553 | 0.13 | air |  |
| 3 | 37.715 | 5.56 | 1.497 / 81.6 | element 2 |
| 4 | -155.611 | 1.04 | air |  |
| 5 | -115.267 | 1.63 | 1.72047 / 34.7 | element 3 |
| 6 | 78.877 | 12.24 | air |  |
| 7 | 15.977 | 2.13 | 1.58913 / 61 | element 4 |
| 8 | 13.989 | 6.65 | air |  |
| 9 | -80.934 | 2.01 | 1.78472 / 25.7 | element 5 |
| 10 | -20.879 | 0.88 | 1.65412 / 39.7 | element 6 |
| 11 | 26.949 | 9.83 | air |  |
| 12 | 55.81 | 0.75 | 1.72916 / 54.7 | element 7 |
| 13 | 20.592 | 2.27 | 1.61272 / 58.7 | element 8 |
| 14 | -70.248 | 37.20153 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.33 | mm | 0.149 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
