# Zoom lens, 11 elements, 20.32 to 30.536 mm, f/2.1 to 3.2

- lens: US4889416A/example-2
- source: US4889416A
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 20.32 to 30.536
- f_number: 2.1 to 3.2
- half_field_deg: 11.4
- magnification: -0.02 to -0.0303
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Finite distance zoom lens". It has 11
elements with spherical surfaces only. The focal length is 20.32 to 30.536 mm at f/2.1 to 3.2, with
a half field of 11.4 degrees. It is used at a magnification of -0.02 to -0.0303. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d6 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 20.32 | 2.1 | 11.4 | 1006.172 | -0.02 | 18.641 | 14.89424 |
| 2 | 30.536 | 3.2 | 11.4 | 1015.686 | -0.0303 | 2.758 | 21.276 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.243 | 1.5 | 1.6935 / 53.2 | element 1 |
| 2 | 15.697 | 5.118 | air |  |
| 3 | 17.879 | 2.251 | 1.69895 / 30.1 | element 2 |
| 4 | 33.97 | 1.353 | air |  |
| 5 | -108.969 | 2.3 | 1.62299 / 58.2 | element 3 |
| 6 | 57.546 | d6 | air |  |
| 7 | 330.2 | 1.5 | 1.84666 / 23.9 | element 4 |
| 8 | 40.666 | 2.794 | 1.7725 / 49.6 | element 5 |
| 9 | -59.947 | 0.366 | air |  |
| 10 | 34.395 | 2.071 | 1.834 / 37.2 | element 6 |
| 11 | 79.699 | 0.2 | air |  |
| 12 | 15.959 | 5.777 | 1.804 / 46.6 | element 7 |
| 13 | 81.623 | 1.734 | air |  |
| 14 | 320.194 | 1.4 | 1.84666 / 23.9 | element 8 |
| 15 | 15.011 | 2.271 | air |  |
| 16 | 22.816 | 1.4 | 1.7552 / 27.5 | element 9 |
| 17 | 12.512 | 3.584 | air |  |
| 18 | 21.008 | 3.665 | 1.8061 / 40.9 | element 10 |
| 19 | -41.448 | 0.752 | air |  |
| 20 | -18.387 | 2 | 1.62004 / 36.3 | element 11 |
| 21 | -27.652 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.32 | mm | 0.0813 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 30.536 | mm | 0.122 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnifications 50 and 33, from the film to the screen, and no object
  distance. The table starts at the screen, so the magnifications here are -1/50 and -1/33. The
  object distance and the last thickness are calculated from them.
