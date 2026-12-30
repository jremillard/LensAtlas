# Telephoto lens, 16 elements, 778.44 mm, f/5.8

- lens: US11307394B2/embodiment-4
- source: US11307394B2
- example: Embodiment 4, in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 778.44
- f_number: 5.8
- half_field_deg: 1.59
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus". It has 16 elements with spherical surfaces only. The focal length is 778.44 mm at f/5.8,
with a half field of 1.59 degrees. The table gives it focused at infinity and at one near distance,
to a magnification of -1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.59 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d16 | d19 | d24 |
|---|---|---|---|---|
| 1 | infinity | 69.27 | 1 | 54.46 |
| 2 | 506.04 | 8.17 | 106.56 | 10 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 580 | 6 | 1.51633 / 64.1 | element 1 |
| 2 | 1000 | 1 | air |  |
| 3 | 239.25 | 15.38 | 1.43387 / 95.1 | element 2 |
| 4 | -1020.527 | 50 | air |  |
| 5 | 158.349 | 14.99 | 1.43387 / 95.1 | element 3 |
| 6 | -1414.545 | 0.86 | air |  |
| 7 | -802.141 | 4.45 | 1.804 / 46.6 | element 4 |
| 8 | 348.886 | 1 | air |  |
| 9 | 89.605 | 14.2 | 1.497 / 81.5 | element 5 |
| 10 | 232.381 | 1 | air |  |
| 11 | 110.039 | 5 | 1.651 / 56.2 | element 6 |
| 12 | 68.461 | 111.6 | air |  |
| 13 | infinity | 0 | air | stop |
| 14 | 75.237 | 3.71 | 1.68893 / 31.1 | element 7 |
| 15 | 118.008 | 2 | 1.883 / 40.8 | element 8 |
| 16 | 55.673 | d16 | air |  |
| 17 | 58.154 | 1.9 | 1.90366 / 31.3 | element 9 |
| 18 | 53.343 | 5.46 | 1.497 / 81.5 | element 10 |
| 19 | -291.57 | d19 | air |  |
| 20 | 57.951 | 2.75 | 1.8081 / 22.8 | element 11 |
| 21 | 180.26 | 1.62 | 1.7725 / 49.6 | element 12 |
| 22 | 33.084 | 1.94 | air |  |
| 23 | -1220.867 | 1.57 | 1.741 / 52.6 | element 13 |
| 24 | 70.625 | d24 | air |  |
| 25 | 56.298 | 3.3 | 1.60562 / 43.7 | element 14 |
| 26 | 61.864 | 53.61 | air |  |
| 27 | 181.266 | 10.28 | 1.65412 / 39.7 | element 15 |
| 28 | -60.671 | 2 | 1.8081 / 22.8 | element 16 |
| 29 | -118.632 | 48.66 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 778.44 | mm | 3.11 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 48.66 | mm | 0.389 | printed | lens table of Embodiment 4 in text.md |
| magnification_2 | magnification | position 2 | -1 |  | 0.01 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 16, 19, 24 of the patent change with the object distance. The table gives
  all printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
- The table prints a magnification of -0.53, the value of embodiment 3. The text about the drawings
  says -1.00, and the spaces give that.
