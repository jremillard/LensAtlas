# Telephoto lens, 9 elements, 400 mm, f/5.6

- lens: US4966449A/example-3
- source: US4966449A
- example: Example 3, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 400
- f_number: 5.6
- half_field_deg: 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system". It
has 9 elements with spherical surfaces only. The focal length is 400 mm at f/5.6, with a half field
of 3.1 degrees. The table gives it focused at infinity and at one near distance, to a magnification
of -0.16.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d11 | d17 |
|---|---|---|---|
| 1 | infinity | 6 | 77.900146 |
| 2 | 2552 | 32.97 | 50.930146 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.703 | 9.1 | 1.497 / 81.6 | element 1 |
| 2 | -2998.286 | 0.8 | air |  |
| 3 | 86.077 | 8 | 1.497 / 81.6 | element 2 |
| 4 | 293.36 | 30.5 | air |  |
| 5 | 37582.545 | 3.5 | 1.834 / 37.2 | element 3 |
| 6 | 65.513 | 2 | air |  |
| 7 | 50.961 | 7.1 | 1.497 / 81.6 | element 4 |
| 8 | 281.514 | 53.4 | air |  |
| 9 | 84.832 | 4.5 | 1.5927 / 35.3 | element 5 |
| 10 | -38.095 | 2 | 1.804 / 46.6 | element 6 |
| 11 | 234.81 | d11 | air |  |
| 12 | 141.258 | 2.2 | 1.804 / 46.6 | element 7 |
| 13 | 35.222 | 1 | air |  |
| 14 | 34.042 | 2.3 | 1.80518 / 25.4 | element 8 |
| 15 | 43.758 | 35 | air |  |
| 16 | 55.97 | 2.7 | 1.64769 / 33.8 | element 9 |
| 17 | 77.889 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 400 | mm | 1.6 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 77.9 | mm | 0.312 | printed | lens table of Example 3 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 50.9301 | mm | 0.2 | printed | lens table of Example 3 in text.md |
| magnification_2 | magnification | position 2 | -0.16 |  | 0.0016 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 11 of the patent changes with the object distance. The table gives all
  printed settings.
- The patent prints the distance from the object to the image plane, 2800 mm. The object distance
  from surface 1 follows from it.
- The total length does not change, so the image distance shrinks as d11 grows.
- The table prints 30.97 for the second value of d11. This is a misprint of 32.97: only then do the
  printed distance of 2800 mm and the magnification of -0.160 follow.
