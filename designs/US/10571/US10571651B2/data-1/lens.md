# Zoom lens, 12 elements, 51.4 to 50.3 mm, f/2.88 to 4

- lens: US10571651B2/data-1
- source: US10571651B2
- example: Numerical Data 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 51.4 to 50.3
- f_number: 2.88 to 4
- half_field_deg: 33.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Image pickup optical system, image pickup
apparatus having the image pickup optical system, lens apparatus having the image pickup optical
system, and image pickup system having the image pickup optical system". It has 12 elements with
spherical surfaces only. The focal length is 51.4 to 50.3 mm at f/2.88 to 4, with a half field of
33.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d6 | d10 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 51.4 | 2.88 | 33.2 | infinity | 1.01 | 7.61 | 55.96 |
| 2 | 50.3 | 4 | 33.2 | 94.302 | 6.84 | 1.78 | 81.07 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.017 | 2.6 | 1.5927 / 35.3 | element 1 |
| 2 | 24.876 | 13.45 | air |  |
| 3 | -140.44 | 2.2 | 1.5927 / 35.3 | element 2 |
| 4 | 46.402 | 5.97 | air |  |
| 5 | 49.736 | 9.35 | 1.7495 / 35.3 | element 3 |
| 6 | -124.558 | d6 | air |  |
| 7 | 71.41 | 2 | 1.65412 / 39.7 | element 4 |
| 8 | 28.981 | 6.9 | air |  |
| 9 | 33.591 | 5 | 1.85478 / 24.8 | element 5 |
| 10 | 83.69 | d10 | air |  |
| 11 | 79.836 | 8.4 | 1.497 / 81.5 | element 6 |
| 12 | -25.138 | 1.9 | 1.8 / 29.8 | element 7 |
| 13 | -37.507 | 0.2 | air |  |
| 14 | 40 | 7.2 | 1.618 / 63.4 | element 8 |
| 15 | -40 | 1.3 | 1.65412 / 39.7 | element 9 |
| 16 | 30.497 | 4.44 | air |  |
| 17 | infinity | 6.53 | air | stop |
| 18 | -19.525 | 1.2 | 1.95375 / 32.3 | element 10 |
| 19 | 139.306 | 5.5 | 1.497 / 81.5 | element 11 |
| 20 | -20.756 | 0.4 | air |  |
| 21 | -477.536 | 4.3 | 2.001 / 29.1 | element 12 |
| 22 | -43.8 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.4 | mm | 0.206 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 55.96 | mm | 0.224 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.2 deg, position 1 | 33.63 | mm | 0.673 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 50.3 | mm | 0.201 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 81.07 | mm | 0.324 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 33.2 deg, position 2 | 33.63 | mm | 0.673 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, distance
  to the image, object distance.
- Position 2 is the close-up at -0.5 times, not a second zoom state; its object distance (94.30 from
  surface 1) is not printed and follows from the printed spacings, BF 81.07 and that magnification.
- **Doubtful value** `bf_2` (calculated 55.9265): 81.07 is the back distance of the close-up (finite
  object); the calculated 55.93 is the back focus for an infinite object.
- **Doubtful value** `ih_2` (calculated 42.9679): the printed image height is 33.63 mm in the
  close-up too; a height calculated from the half field of view does not apply at this
  magnification.
