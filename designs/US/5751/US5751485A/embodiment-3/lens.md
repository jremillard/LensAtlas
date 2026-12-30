# Telephoto lens, 10 elements, 105 mm, f/2.8

- lens: US5751485A/embodiment-3
- source: US5751485A
- example: Embodiment 3, in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 105
- f_number: 2.8
- half_field_deg: 11.57
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Lens capable of short distance photographing
with vibration reduction function". It has 10 elements with spherical surfaces only. The focal
length is 105 mm at f/2.8, with a half field of 11.57 degrees. The table gives it focused at
infinity and at one near distance, to a magnification of -0.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.57 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d11 |
|---|---|---|---|
| 1 | infinity | 15.15181 | 6.15144 |
| 2 | 254.62 | 21.84721 | 32.39224 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.523 | 5 | 1.77279 / 49.44 | element 1 |
| 2 | -1424.01 | 0.15 | air |  |
| 3 | 28.645 | 5 | 1.72 / 50.28 | element 2 |
| 4 | 52.701 | 2 | air |  |
| 5 | 87.012 | 2 | 1.7495 / 35.19 | element 3 |
| 6 | 24.5736 | d6 | air |  |
| 7 | -32.529 | 2 | 1.68893 / 31.15 | element 4 |
| 8 | 344.855 | 10.5 | 1.7335 / 51.11 | element 5 |
| 9 | -41.801 | 3 | air |  |
| 10 | 178.019 | 5 | 1.6935 / 53.76 | element 6 |
| 11 | -91.1694 | d11 | air |  |
| 12 | -199.138 | 4 | 1.62588 / 35.64 | element 7 |
| 13 | -55.691 | 2 | air |  |
| 14 | -114.236 | 1.8 | 1.79668 / 45.52 | element 8 |
| 15 | 50.871 | 1.8 | air |  |
| 16 | 47.213 | 6 | 1.62588 / 35.64 | element 9 |
| 17 | -234.314 | 4.6 | air |  |
| 18 | -38.374 | 2 | 1.80454 / 39.59 | element 10 |
| 19 | -76.9281 | 43.746477 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 105 | mm | 0.42 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.74657 | mm | 0.175 | printed | lens table of Embodiment 3 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it stands between the first and the second group, in the space behind
  surface 6. The table does not print its place.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 6, 11 of the patent change with the object distance. The table gives all
  printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
