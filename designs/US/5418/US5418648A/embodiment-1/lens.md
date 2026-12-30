# Copying lens with a variable focal length, 7 elements, 141.88 to 106.25 mm, f/8 to 6.9

- lens: US5418648A/embodiment-1
- source: US5418648A
- example: Embodiment 1, in text.md
- type: copying lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 141.92 to 106.36
- f_number: 8 to 6.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A copying lens with a variable focal length by Fuji Photo Optical Co., Ltd. from the patent
"Varifocal lens system". It has 7 elements with spherical surfaces only. The focal length is 141.92
to 106.36 mm at f/8 to 6.9. The table gives 3 positions.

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
| 1 | 425.317 | 141.92 | 8 | 48.8 | 1.474 | 199.03407 |
| 2 | 441.795 | 121.05 | 7.3 | 44.2 | 18.195 | 165.64207 |
| 3 | 444.163 | 106.36 | 6.9 | 34.6 | 33.904 | 147.44317 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.22 | 10 | 1.713 / 53.9 | element 1 |
| 2 | -58.52 | 4.31 | 1.58144 / 40.8 | element 2 |
| 3 | 62.443 | 17.5 | air |  |
| 4 | -42.706 | 2.5 | 1.56873 / 63.1 | element 3 |
| 5 | 55.226 | 11.5 | 1.60342 / 38 | element 4 |
| 6 | -89.976 | d6 | air |  |
| 7 | 54.148 | 4.8 | 1.713 / 53.9 | element 5 |
| 8 | -72.787 | 3.5 | air |  |
| 9 | -43.474 | 14.48 | 1.5927 / 35.4 | element 6 |
| 10 | 57 | 1.1 | air |  |
| 11 | 1276.271 | 5 | 1.48749 / 70.4 | element 7 |
| 12 | -41.233 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 141.92 | mm | 0.568 | printed | Table 1 in text.md |
| magnification_1 | magnification | position 1 | -0.42017 |  | 0.002 | printed | Table 1 in text.md |
| image_distance_1 | image distance | position 1 | 198.82 | mm | 0.795 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 121.05 | mm | 0.484 | printed | Table 1 in text.md |
| magnification_2 | magnification | position 2 | -0.30675 |  | 0.002 | printed | Table 1 in text.md |
| image_distance_2 | image distance | position 2 | 165.5 | mm | 0.662 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 106.36 | mm | 0.425 | printed | Table 1 in text.md |
| magnification_3 | magnification | position 3 | -0.25000 |  | 0.002 | printed | Table 1 in text.md |
| image_distance_3 | image distance | position 3 | 147.34 | mm | 0.589 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed "finite back focal length" is the distance from the last surface to the negative at
  this magnification.
- Object distance: calculated from the printed magnifications -1/2.38, -1/3.26, -1/4. The object is
  the photographic print, the image is the negative; in use the light goes the other way.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.