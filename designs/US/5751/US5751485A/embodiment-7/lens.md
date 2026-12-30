# Telephoto lens, 13 elements, 199.997 mm, f/4

- lens: US5751485A/embodiment-7
- source: US5751485A
- example: Embodiment 7, in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 199.997
- f_number: 4
- half_field_deg: 6.16
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Lens capable of short distance photographing
with vibration reduction function". It has 13 elements with spherical surfaces only. The focal
length is 199.997 mm at f/4, with a half field of 6.16 degrees. The table gives it focused at
infinity and at 2 near distances, to a magnification of -1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.16 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d5 | d8 | d14 |
|---|---|---|---|---|
| 1 | infinity | 6.6433 | 5.14048 | 45.12495 |
| 2 | 480.36 | 14.2099 | 17.75138 | 32.51405 |
| 3 | 272.36 | 6.6433 | 37.14078 | 13.12465 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 197.7383 | 2.5 | 1.80384 / 33.89 | element 1 |
| 2 | 85.6098 | 7 | 1.49782 / 82.52 | element 2 |
| 3 | -206.2828 | 0.3 | air |  |
| 4 | 71.6067 | 6 | 1.49782 / 82.52 | element 3 |
| 5 | 431.0537 | d5 | air |  |
| 6 | 79.0168 | 2.5 | 1.79631 / 40.9 | element 4 |
| 7 | 39.9554 | 8.8 | 1.60311 / 60.64 | element 5 |
| 8 | 478.742 | d8 | air |  |
| 9 | 196.4322 | 2 | 1.6228 / 57.03 | element 6 |
| 10 | 31.4573 | 5 | 1.80384 / 33.89 | element 7 |
| 11 | 62.3232 | 3.7 | air |  |
| 12 | -105.6139 | 4 | 1.80518 / 25.41 | element 8 |
| 13 | -58.945 | 2 | 1.62041 / 60.14 | element 9 |
| 14 | 49.1628 | d14 | air |  |
| 15 | 1206.1834 | 2 | 1.68893 / 31.08 | element 10 |
| 16 | 69.6055 | 6 | 1.62041 / 60.14 | element 11 |
| 17 | -59.1728 | 46.5 | air |  |
| 18 | -72.7684 | 2.5 | 1.77279 / 49.45 | element 12 |
| 19 | -436.1421 | 0.4 | air |  |
| 20 | 86.7935 | 6 | 1.54814 / 45.87 | element 13 |
| 21 | 799.3808 | 58.80843 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 199.997 | mm | 0.8 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 58.8087 | mm | 0.235 | printed | lens table of Embodiment 7 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | lens table of Embodiment 7 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.01 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it stands between the second and the third group. The table does not
  print its place.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 5, 8, 14 of the patent change with the object distance. The table gives
  all printed settings.
- The object distance of the near settings is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
