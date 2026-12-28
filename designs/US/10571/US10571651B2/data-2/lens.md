# Zoom lens, 12 elements, 51.25 to 49.32 mm, f/2.88 to 4.7

- lens: US10571651B2/data-2
- source: US10571651B2
- example: Numerical Data 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 51.25 to 49.32
- f_number: 2.88 to 4.7
- half_field_deg: 32.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Image pickup optical system, image pickup
apparatus having the image pickup optical system, lens apparatus having the image pickup optical
system, and image pickup system having the image pickup optical system". It has 12 elements with
spherical surfaces only. The focal length is 51.25 to 49.32 mm at f/2.88 to 4.7, with a half field
of 32.49 degrees. The table gives 2 positions.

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
| 1 | 51.25 | 2.88 | 32.49 | infinity | 1 | 7.61 | 56.02 |
| 2 | 49.32 | 4.7 | 32.49 | 63.353 | 7.61 | 1 | 90.55 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.59 | 2.3 | 1.5927 / 35.3 | element 1 |
| 2 | 25.173 | 13.07 | air |  |
| 3 | -101.429 | 2.2 | 1.5927 / 35.3 | element 2 |
| 4 | 44.727 | 2.99 | air |  |
| 5 | 46.27 | 13 | 1.7495 / 35.3 | element 3 |
| 6 | -100 | d6 | air |  |
| 7 | 75.985 | 1.8 | 1.65412 / 39.7 | element 4 |
| 8 | 29.614 | 8.35 | air |  |
| 9 | 35.079 | 4.9 | 1.80518 / 25.4 | element 5 |
| 10 | 139.342 | d10 | air |  |
| 11 | 50.228 | 8.9 | 1.497 / 81.5 | element 6 |
| 12 | -26.687 | 1.9 | 1.85478 / 24.8 | element 7 |
| 13 | -40.548 | 0.2 | air |  |
| 14 | 27.561 | 5 | 1.48749 / 70.2 | element 8 |
| 15 | 74.852 | 1.3 | 1.7495 / 35.3 | element 9 |
| 16 | 22.455 | 8.18 | air |  |
| 17 | infinity | 3.81 | air | stop |
| 18 | -17.787 | 1.1 | 1.95375 / 32.3 | element 10 |
| 19 | 149.117 | 5.6 | 1.497 / 81.5 | element 11 |
| 20 | -20.853 | 0.2 | air |  |
| 21 | -738.166 | 4.3 | 1.95375 / 32.3 | element 12 |
| 22 | -37.145 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.25 | mm | 0.205 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 56.02 | mm | 0.224 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.49 deg, position 1 | 32.63 | mm | 0.653 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 49.32 | mm | 0.197 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 90.55 | mm | 0.362 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 32.49 deg, position 2 | 32.63 | mm | 0.653 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, distance
  to the image, object distance.
- Position 2 is the close-up at -0.7 times, not a second zoom state; its object distance (63.35 from
  surface 1) is not printed and follows from the printed spacings, BF 90.55 and that magnification.
- **Doubtful value** `bf_2` (calculated 56.0421): 90.55 is the back distance of the close-up (finite
  object); the calculated 56.04 is the back focus for an infinite object.
- **Doubtful value** `ih_2` (calculated 46.2042): the printed image height is 32.63 mm in the
  close-up too; a height calculated from the half field of view does not apply at this
  magnification.
