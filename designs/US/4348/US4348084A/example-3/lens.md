# Telephoto lens, 7 elements, 100 mm, f/2.8

- lens: US4348084A/example-3
- source: US4348084A
- example: Example 3, in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 4.12
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Tele-photographic lens of large aperture
ratio". It has 7 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a
half field of 4.12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.949 | 8 | 1.497 / 81.6 | element 1 |
| 2 | -53.319 | 1.92 | air |  |
| 3 | -48.599 | 1.666 | 1.77551 / 37.8 | element 2 |
| 4 | -384.929 | 0.333 | air |  |
| 5 | 34.351 | 5.333 | 1.497 / 81.6 | element 3 |
| 6 | 808.551 | 11.182 | air |  |
| 7 | 15.225 | 1.931 | 1.58913 / 61.1 | element 4 |
| 8 | 12.986 | 5.555 | air |  |
| 9 | 127.952 | 1.666 | 1.7552 / 27.5 | element 5 |
| 10 | -64.236 | 0.666 | 1.66755 / 41.9 | element 6 |
| 11 | 25.975 | 8.322 | air |  |
| 12 | 108.111 | 1.333 | 1.70154 / 41.1 | element 7 |
| 13 | -823.619 | 42.269689 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 42.21 | mm | 0.169 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
