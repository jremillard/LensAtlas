# Copying lens with a variable focal length, 7 elements, 169.66 to 144.29 mm, f/8.9 to 8

- lens: US5353161A/embodiment-2
- source: US5353161A
- example: Embodiment 2, in text.md
- type: copying lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 170.11 to 144.54
- f_number: 8.9 to 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A copying lens with a variable focal length by Fuji Photo Optical Co., Ltd. from the patent
"Variable focal length lens". It has 7 elements with spherical surfaces only. The focal length is
170.11 to 144.54 mm at f/8.9 to 8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 48.8.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | object distance | focal length | F-number | image height | d4 | d13 |
|---|---|---|---|---|---|---|
| 1 | 397.705 | 170.11 | 8.9 | 39.6 | 7.819 | 219.61563 |
| 2 | 436.617 | 155.12 | 8.3 | 48.8 | 20.87 | 167.80625 |
| 3 | 447.493 | 144.54 | 8.0 | 48.8 | 31.704 | 146.16330 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.848 | 4.5 | 1.60342 / 38 | element 1 |
| 2 | 111.271 | 2.1 | air |  |
| 3 | -139.911 | 2 | 1.51823 / 59 | element 2 |
| 4 | 97.205 | d4 | air |  |
| 5 | 60.049 | 5 | 1.744 / 44.9 | element 3 |
| 6 | -479.256 | 16.12 | air |  |
| 7 | 42.664 | 6 | 1.618 / 63.4 | element 4 |
| 8 | -61.681 | 1.5 | 1.71736 / 29.5 | element 5 |
| 9 | 36.749 | 28.17 | air |  |
| 10 | -26.593 | 2 | 1.58904 / 53.2 | element 6 |
| 11 | -57.313 | 1 | air |  |
| 12 | -106.1 | 6.5 | 1.72825 / 28.3 | element 7 |
| 13 | -41.97 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 170.11 | mm | 0.68 | printed | Table 4 in text.md |
| magnification_1 | magnification | position 1 | -0.72464 |  | 0.002 | printed | Table 4 in text.md |
| image_distance_1 | image distance | position 1 | 219.56 | mm | 0.878 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 155.12 | mm | 0.62 | printed | Table 4 in text.md |
| magnification_2 | magnification | position 2 | -0.50000 |  | 0.002 | printed | Table 4 in text.md |
| image_distance_2 | image distance | position 2 | 167.73 | mm | 0.671 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 144.54 | mm | 0.578 | printed | Table 4 in text.md |
| magnification_3 | magnification | position 3 | -0.41667 |  | 0.002 | printed | Table 4 in text.md |
| image_distance_3 | image distance | position 3 | 146.08 | mm | 0.584 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed "finite back focal length" is the distance from the last surface to the negative at
  this magnification.
- Object distance: calculated from the printed magnifications -1/1.38, -1/2, -1/2.4. The object is
  the photographic print, the image is the negative; in use the light goes the other way.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
