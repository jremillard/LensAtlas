# Zoom lens, 11 elements, 51.65 to 49.59 mm, f/2.88 to 4

- lens: US10571651B2/data-3
- source: US10571651B2
- example: Numerical Data 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 51.65 to 49.59
- f_number: 2.88 to 4
- half_field_deg: 33.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Image pickup optical system, image pickup
apparatus having the image pickup optical system, lens apparatus having the image pickup optical
system, and image pickup system having the image pickup optical system". It has 11 elements with
spherical surfaces only. The focal length is 51.65 to 49.59 mm at f/2.88 to 4, with a half field of
33.07 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d6 | d10 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 51.65 | 2.88 | 33.07 | infinity | 0.94 | 7.61 | 57.68 |
| 2 | 49.59 | 4 | 33.07 | 64.676 | 6.9 | 1.65 | 91.79 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.913 | 1.8 | 1.57501 / 41.5 | element 1 |
| 2 | 22.917 | 12.6 | air |  |
| 3 | -213.186 | 1.4 | 1.60342 / 38 | element 2 |
| 4 | 42.834 | 1.14 | air |  |
| 5 | 34.281 | 8.5 | 1.66998 / 39.3 | element 3 |
| 6 | -198.193 | d6 | air |  |
| 7 | 98.2 | 1.4 | 1.6779 / 55.3 | element 4 |
| 8 | 28.251 | 7.32 | air |  |
| 9 | 36.514 | 4.2 | 1.95375 / 32.3 | element 5 |
| 10 | 161.103 | d10 | air |  |
| 11 | 71.427 | 8.2 | 1.497 / 81.5 | element 6 |
| 12 | -24.115 | 1.8 | 1.78472 / 25.7 | element 7 |
| 13 | -37.517 | 9.59 | air |  |
| 14 | infinity | 1.99 | air | stop |
| 15 | 34.015 | 2.9 | 1.7495 / 35.3 | element 8 |
| 16 | 26.603 | 4.87 | air |  |
| 17 | -18.44 | 1 | 1.95375 / 32.3 | element 9 |
| 18 | 101.982 | 6.5 | 1.497 / 81.5 | element 10 |
| 19 | -21.254 | 0.15 | air |  |
| 20 | 2345.521 | 6.1 | 1.91082 / 35.3 | element 11 |
| 21 | -39.109 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.65 | mm | 0.207 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 57.68 | mm | 0.231 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.07 deg, position 1 | 33.63 | mm | 0.673 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 49.59 | mm | 0.198 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 91.79 | mm | 0.367 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 33.07 deg, position 2 | 33.63 | mm | 0.673 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, distance to the image, object distance.
- Position 2 is the close-up at -0.7 times, not a second zoom state; its object distance (64.68 from
  surface 1) is not printed and follows from the printed spacings, BF 91.79 and that magnification.
- **Doubtful value** `bf_2` (calculated 57.0576): 91.79 is the back distance of the close-up (finite
  object); the calculated 57.06 is the back focus for an infinite object.
- **Doubtful value** `ih_2` (calculated 44.2264): the printed image height is 33.63 mm in the
  close-up too; a height calculated from the half field of view does not apply at this
  magnification.
