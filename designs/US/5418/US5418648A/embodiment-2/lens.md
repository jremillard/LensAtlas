# Copying lens with a variable focal length, 7 elements, 141.93 to 106.36 mm, f/8 to 6.9

- lens: US5418648A/embodiment-2
- source: US5418648A
- example: Embodiment 2, in text.md
- type: copying lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 141.88 to 106.25
- f_number: 8 to 6.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A copying lens with a variable focal length by Fuji Photo Optical Co., Ltd. from the patent
"Varifocal lens system". It has 7 elements with spherical surfaces only. The focal length is 141.88
to 106.25 mm at f/8 to 6.9. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 48.8.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | focal length | F-number | image height | d6 | d12 |
|---|---|---|---|---|---|---|
| 1 | 426.43 | 141.88 | 8 | 48.8 | 1.909 | 198.02610 |
| 2 | 442.14 | 120.09 | 7.3 | 44.2 | 19.373 | 164.87970 |
| 3 | 443.78 | 106.25 | 6.9 | 34.6 | 35.822 | 146.82179 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.804 | 10 | 1.72 / 50.3 | element 1 |
| 2 | -58.965 | 4.31 | 1.60342 / 38 | element 2 |
| 3 | 62.024 | 16.32 | air |  |
| 4 | -43.535 | 2.5 | 1.56872 / 63.1 | element 3 |
| 5 | 51.472 | 11.6 | 1.60342 / 38 | element 4 |
| 6 | -88.822 | d6 | air |  |
| 7 | 54.205 | 4.8 | 1.713 / 53.9 | element 5 |
| 8 | -70.568 | 3.5 | air |  |
| 9 | -43.035 | 14.48 | 1.5927 / 35.4 | element 6 |
| 10 | 57.384 | 1.1 | air |  |
| 11 | 6989.799 | 5 | 1.48749 / 70.4 | element 7 |
| 12 | -41.752 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 141.88 | mm | 0.568 | printed | Table 4 in text.md |
| magnification_1 | magnification | position 1 | -0.42017 |  | 0.002 | printed | Table 4 in text.md |
| image_distance_1 | image distance | position 1 | 198.03 | mm | 0.792 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 120.09 | mm | 0.48 | printed | Table 4 in text.md |
| magnification_2 | magnification | position 2 | -0.30675 |  | 0.002 | printed | Table 4 in text.md |
| image_distance_2 | image distance | position 2 | 164.88 | mm | 0.66 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 106.25 | mm | 0.425 | printed | Table 4 in text.md |
| magnification_3 | magnification | position 3 | -0.25000 |  | 0.002 | printed | Table 4 in text.md |
| image_distance_3 | image distance | position 3 | 146.82 | mm | 0.587 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- `f_2` is 120.987 in the trace, printed 120.09. The printed number is probably a misprint for 120.99,
  since the other focal lengths and all three image distances agree.
- The printed "finite back focal length" is the distance from the last surface to the negative at
  this magnification.
- Object distance: calculated from the printed magnifications -1/2.38, -1/3.26, -1/4. The object is
  the photographic print, the image is the negative; in use the light goes the other way.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.