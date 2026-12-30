# Camera lens, 6 elements, 100 mm, f/3.5

- lens: US4099850A/example-2
- source: US4099850A
- example: Example 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Wide angle photographic lens". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of
37.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 897.87 | 8.026 | 1.62374 / 47 | element 1 |
| 2 | -3310.382 | 0.343 | air |  |
| 3 | 136.893 | 4.253 | 1.62041 / 60.3 | element 2 |
| 4 | 53.14 | 93.631 | air |  |
| 5 | 84.333 | 9.603 | 1.70154 / 41.1 | element 3 |
| 6 | -174.397 | 19.206 | air |  |
| 7 | -76.308 | 15.434 | 1.7552 / 27.5 | element 4 |
| 8 | 115.28 | 3.773 | air |  |
| 9 | -306.739 | 9.26 | 1.62041 | element 5 |
| 10 | -64.352 | 0.343 | air |  |
| 11 | 287.241 | 8.574 | 1.58913 / 61.2 | element 6 |
| 12 | -166.025 | 132.017906 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 132.016 | mm | 0.528 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
