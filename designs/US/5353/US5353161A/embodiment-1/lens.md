# Copying lens with a variable focal length, 7 elements, 170.11 to 144.54 mm, f/8.9 to 8

- lens: US5353161A/embodiment-1
- source: US5353161A
- example: Embodiment 1, in text.md
- type: copying lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 170.02 to 144.62
- f_number: 8.9 to 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A copying lens with a variable focal length by Fuji Photo Optical Co., Ltd. from the patent
"Variable focal length lens". It has 7 elements with spherical surfaces only. The focal length is
170.02 to 144.62 mm at f/8.9 to 8. The table gives 3 positions.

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
| 1 | 399.536 | 170.02 | 8.8 | 39.6 | 7.69 | 217.35942 |
| 2 | 437.138 | 155.12 | 8.3 | 48.8 | 21.783 | 165.92468 |
| 3 | 447.15 | 144.62 | 8.0 | 48.8 | 33.471 | 144.52689 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.894 | 4.5 | 1.62004 / 36.3 | element 1 |
| 2 | 113.525 | 2.1 | air |  |
| 3 | -153.949 | 2 | 1.51742 / 52.2 | element 2 |
| 4 | 85.933 | d4 | air |  |
| 5 | 60.875 | 5 | 1.744 / 44.9 | element 3 |
| 6 | -460.386 | 16.12 | air |  |
| 7 | 43.284 | 6 | 1.618 / 63.4 | element 4 |
| 8 | -64.515 | 1.5 | 1.71736 / 29.5 | element 5 |
| 9 | 36.963 | 28.67 | air |  |
| 10 | -26.798 | 2 | 1.58904 / 53.2 | element 6 |
| 11 | -58.238 | 1 | air |  |
| 12 | -101.572 | 6.5 | 1.72825 / 28.3 | element 7 |
| 13 | -41.523 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 170.02 | mm | 0.68 | printed | Table 1 in text.md |
| magnification_1 | magnification | position 1 | -0.72464 |  | 0.002 | printed | Table 1 in text.md |
| image_distance_1 | image distance | position 1 | 217.85 | mm | 0.871 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 155.12 | mm | 0.62 | printed | Table 1 in text.md |
| magnification_2 | magnification | position 2 | -0.50000 |  | 0.002 | printed | Table 1 in text.md |
| image_distance_2 | image distance | position 2 | 166.41 | mm | 0.666 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 144.62 | mm | 0.578 | printed | Table 1 in text.md |
| magnification_3 | magnification | position 3 | -0.41667 |  | 0.002 | printed | Table 1 in text.md |
| image_distance_3 | image distance | position 3 | 145.03 | mm | 0.58 | printed | Table 1 in text.md |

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
