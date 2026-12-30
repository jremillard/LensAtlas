# Telephoto lens, 9 elements, 400 mm, f/5.6

- lens: US4966449A/example-2
- source: US4966449A
- example: Example 2, in text.md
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
| 1 | infinity | 4.7 | 78.224347 |
| 2 | 2552.5 | 31.53 | 51.394347 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.419 | 10.6 | 1.497 / 81.6 | element 1 |
| 2 | infinity | 0.8 | air |  |
| 3 | 88.86 | 7.2 | 1.497 / 81.6 | element 2 |
| 4 | 192.038 | 35.1 | air |  |
| 5 | -1334.632 | 3.5 | 1.8061 / 33.3 | element 3 |
| 6 | 72.926 | 2 | air |  |
| 7 | 61.327 | 5.6 | 1.497 / 81.6 | element 4 |
| 8 | 265.074 | 53.4 | air |  |
| 9 | 72.591 | 4.2 | 1.5927 / 35.3 | element 5 |
| 10 | -45.428 | 2.1 | 1.804 / 46.6 | element 6 |
| 11 | 193.949 | d11 | air |  |
| 12 | -3804.516 | 2.8 | 1.5927 / 35.3 | element 7 |
| 13 | -57.441 | 3.6 | air |  |
| 14 | -55.952 | 2.2 | 1.804 / 46.6 | element 8 |
| 15 | 68.333 | 28.28 | air |  |
| 16 | 81.332 | 3.2 | 1.64769 / 33.8 | element 9 |
| 17 | 327.683 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 400 | mm | 1.6 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 78.23 | mm | 0.313 | printed | lens table of Example 2 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 51.3943 | mm | 0.21 | printed | lens table of Example 2 in text.md |
| magnification_2 | magnification | position 2 | -0.159 |  | 0.0016 | printed | lens table of Example 2 in text.md |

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
