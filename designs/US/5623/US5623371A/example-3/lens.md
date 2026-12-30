# Camera lens, 8 elements, 50 mm, f/2.8

- lens: US5623371A/example-3
- source: US5623371A
- example: Example 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 50
- f_number: 2.8
- half_field_deg: 23.71
- magnification: -0.986
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Macro lens system". It has 8 elements
with spherical surfaces only. The focal length is 50 mm at f/2.8, with a half field of 23.71
degrees. The table gives it focused at infinity and at one near distance, to a magnification of
-0.98.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.715 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d2 | d6 | d12 |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 3.0372 | 0.5 |
| 2 | 81.041 | 1.5 | 3.5 | 52.2678 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.7064 | 3.196 | 1.803 / 46.66 | element 1 |
| 2 | -199.4073 | d2 | air |  |
| 3 | 21.1341 | 2.369 | 1.7725 / 49.6 | element 2 |
| 4 | 32.8751 | 1.001 | air |  |
| 5 | 164.0109 | 1.603 | 1.59551 / 39.21 | element 3 |
| 6 | 18.9217 | d6 | air |  |
| 7 | infinity | 6.602 | air | stop |
| 8 | -13.7437 | 1.209 | 1.69895 / 30.12 | element 4 |
| 9 | -130.9168 | 3.869 | 1.7725 / 49.6 | element 5 |
| 10 | -18.401 | 0.14 | air |  |
| 11 | -196.6009 | 3.915 | 1.81554 / 44.36 | element 6 |
| 12 | -36.0406 | d12 | air |  |
| 13 | -126.389 | 5.131 | 1.717 / 47.94 | element 7 |
| 14 | -26.9157 | 1.083 | air |  |
| 15 | -25.7261 | 1.8 | 1.83481 / 42.72 | element 8 |
| 16 | -72.1424 | 38.507708 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50 | mm | 0.2 | printed | lens table of Example 3 in text.md |
| magnification_2 | magnification | position 2 | -0.986 |  | 0.0099 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also prints the spaces for close objects: d2 1.5, d6 3.5, d12 52.2678 at the
  magnification -0.986.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 2, 6, 12 of the patent change with the object distance. The table gives
  all printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
