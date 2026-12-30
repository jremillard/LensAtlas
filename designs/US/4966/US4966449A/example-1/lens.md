# Telephoto lens, 9 elements, 300 mm, f/4.5

- lens: US4966449A/example-1
- source: US4966449A
- example: Example 1, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 300
- f_number: 4.5
- half_field_deg: 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system". It
has 9 elements with spherical surfaces only. The focal length is 300 mm at f/4.5, with a half field
of 4.1 degrees. The table gives it focused at infinity and at one near distance, to a magnification
of -0.16.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d11 | d17 |
|---|---|---|---|
| 1 | infinity | 5 | 60.005315 |
| 2 | 1905 | 19.96 | 45.045315 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.335 | 10.5 | 1.497 / 81.6 | element 1 |
| 2 | -3296.081 | 0.7 | air |  |
| 3 | 63.593 | 8.2 | 1.497 / 81.6 | element 2 |
| 4 | 149.035 | 26.2 | air |  |
| 5 | -3532.739 | 3.1 | 1.834 / 37.2 | element 3 |
| 6 | 44.276 | 1.5 | air |  |
| 7 | 36.532 | 8.4 | 1.497 / 81.6 | element 4 |
| 8 | 2666.57 | 27.1 | air |  |
| 9 | 65.325 | 5.7 | 1.5927 / 35.3 | element 5 |
| 10 | -29.784 | 1.7 | 1.804 / 46.6 | element 6 |
| 11 | 263.183 | d11 | air |  |
| 12 | -154.129 | 2.3 | 1.5927 / 35.3 | element 7 |
| 13 | -67.081 | 1 | air |  |
| 14 | -128.278 | 1.8 | 1.804 / 46.6 | element 8 |
| 15 | 40.136 | 27.9 | air |  |
| 16 | 58.678 | 3.9 | 1.69895 / 30.1 | element 9 |
| 17 | 169.667 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 300 | mm | 1.2 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 60.01 | mm | 0.24 | printed | lens table of Example 1 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 45.0453 | mm | 0.18 | printed | lens table of Example 1 in text.md |
| magnification_2 | magnification | position 2 | -0.163 |  | 0.0016 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 11 of the patent changes with the object distance. The table gives all
  printed settings.
- The patent prints the distance from the object to the image plane, 2100 mm. The object distance
  from surface 1 follows from it.
- The total length does not change, so the image distance shrinks as d11 grows.
