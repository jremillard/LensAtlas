# Camera lens, 7 elements, 28.9 mm, f/2.88

- lens: US5528428A/embodiment-12
- source: US5528428A
- example: Embodiment 12, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 28.9
- f_number: 2.88
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Compact wide-angle objective lens". It has 7
elements with spherical surfaces only. The focal length is 28.9 mm at f/2.88, with a half field of
36.9 degrees. The table gives it focused at infinity and at one near distance, to a magnification of
-0.12.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d5 | d13 |
|---|---|---|---|
| 1 | infinity | 2.6 | 20.839382 |
| 2 | 249.88 | 2.427 | 24.391555 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.1 | 1.5 | 1.54739 / 53.6 | element 1 |
| 2 | 9.2824 | 2.7 | air |  |
| 3 | 12.9097 | 3.9 | 1.84042 / 43.3 | element 2 |
| 4 | -60.1829 | 1.1 | 1.62588 / 35.6 | element 3 |
| 5 | 14.6504 | d5 | air |  |
| 6 | infinity | 2.4 | air | stop |
| 7 | 50.3 | 3.3 | 1.79668 / 45.4 | element 4 |
| 8 | -10.6591 | 1 | 1.6727 / 32.2 | element 5 |
| 9 | 43.956 | 1.4 | air |  |
| 10 | -36.8415 | 3 | 1.79668 / 45.4 | element 6 |
| 11 | -13.0249 | 1.5 | air |  |
| 12 | -9.8051 | 1.5 | 1.58144 / 40.8 | element 7 |
| 13 | -14.8205 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | lens table of Embodiment 12 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 20.83 | mm | 0.0833 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5 of the patent changes with the object distance. The table gives all
  printed settings.
- The patent prints the distance from the object to the image plane, 300 mm. The object distance
  from surface 1 follows from it.
- The table prints Bf = 5.727 for the near setting, a misprint. The image distance was calculated
  from the printed distance of 300 mm.
