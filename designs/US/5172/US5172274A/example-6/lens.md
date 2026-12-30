# Camera lens, 9 elements, 100 mm, f/1.4

- lens: US5172274A/example-6
- source: US5172274A
- example: Example 6, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 14.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo K.K. from the patent "Large aperture, medium telephoto lens
system". It has 9 elements with spherical surfaces only. The focal length is 100 mm at f/1.4, with a
half field of 14.1 degrees. The table gives it focused at infinity and at one near distance, to a
magnification of -0.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d8 | d17 |
|---|---|---|---|
| 1 | infinity | 21.1 | 44.057273 |
| 2 | 976.25 | 9.95 | 55.207273 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.318 | 10.33 | 1.757 / 47.9 | element 1 |
| 2 | 142.77 | 0.23 | air |  |
| 3 | 77.863 | 6.05 | 1.6935 / 53.2 | element 2 |
| 4 | 150.243 | 0.48 | air |  |
| 5 | 49.552 | 6.08 | 1.6935 / 53.2 | element 3 |
| 6 | 65.025 | 6.11 | air |  |
| 7 | 152.087 | 2.33 | 1.7847 / 26.2 | element 4 |
| 8 | 33.363 | d8 | air |  |
| 9 | 71.275 | 5.66 | 1.7725 / 49.6 | element 5 |
| 10 | 11461.308 | 6.94 | air |  |
| 11 | -50.13 | 4.55 | 1.6727 / 32.1 | element 6 |
| 12 | 82.006 | 4.52 | air |  |
| 13 | -92.026 | 2.33 | 1.6727 / 32.1 | element 7 |
| 14 | 55.236 | 11.45 | 1.834 / 37.2 | element 8 |
| 15 | -52.841 | 0.12 | air |  |
| 16 | 95.443 | 4.74 | 1.8061 / 40.9 | element 9 |
| 17 | -785.494 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 44.07 | mm | 0.176 | printed | lens table of Example 6 in text.md |
| magnification_2 | magnification | position 2 | -0.1 |  | 0.001 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8 of the patent changes with the object distance. The table gives all
  printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
