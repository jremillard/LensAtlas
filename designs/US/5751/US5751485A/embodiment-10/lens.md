# Telephoto lens, 10 elements, 105 mm, f/2.86

- lens: US5751485A/embodiment-10
- source: US5751485A
- example: Embodiment 10, in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 105
- f_number: 2.86
- half_field_deg: 11.55
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Lens capable of short distance photographing
with vibration reduction function". It has 10 elements with spherical surfaces only. The focal
length is 105 mm at f/2.86, with a half field of 11.55 degrees. The table gives it focused at
infinity and at 2 near distances, to a magnification of -1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d11 |
|---|---|---|---|
| 1 | infinity | 29.60251 | 3.81331 |
| 2 | 246.63 | 27.91741 | 37.51551 |
| 3 | 143.21 | 26.26181 | 70.62801 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.1351 | 4.3 | 1.6968 / 55.6 | element 1 |
| 2 | -825.4576 | 0.2 | air |  |
| 3 | 34.325 | 6 | 1.6968 / 55.6 | element 2 |
| 4 | 84.7777 | 2 | air |  |
| 5 | 177.7491 | 2 | 1.62588 / 35.7 | element 3 |
| 6 | 26.8115 | d6 | air |  |
| 7 | -30.2229 | 2 | 1.64831 / 33.75 | element 4 |
| 8 | -2217.9336 | 7.5 | 1.6935 / 53.75 | element 5 |
| 9 | -38.62 | 0.2 | air |  |
| 10 | 637.4222 | 4.3 | 1.72 / 50.19 | element 6 |
| 11 | -68.9166 | d11 | air |  |
| 12 | -78.6995 | 3.5 | 1.80458 / 25.5 | element 7 |
| 13 | -53.1971 | 13.2122 | air |  |
| 14 | -41.0458 | 2 | 1.79631 / 40.9 | element 8 |
| 15 | 219.6269 | 1.5618 | air |  |
| 16 | 179.0941 | 4.5 | 1.74443 / 49.52 | element 9 |
| 17 | -80.8457 | 1 | air |  |
| 18 | -107.7394 | 1.5 | 1.84042 / 43.35 | element 10 |
| 19 | -148.5156 | 39.682511 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 105 | mm | 0.42 | printed | lens table of Embodiment 10 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.6833 | mm | 0.159 | printed | lens table of Embodiment 10 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | lens table of Embodiment 10 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.01 | printed | lens table of Embodiment 10 in text.md |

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
- The object distance of the near settings is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
