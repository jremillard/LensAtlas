# Zoom lens, 8 elements, 1 to 1.34 mm, f/6.1 to 7.4

- lens: US10898061B2/example-4
- source: US10898061B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.34
- f_number: 6.1 to 7.4
- half_field_deg: 67.9 to 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by HOYA CORPORATION from the patent "Endoscope magnification optical system, endoscope,
and endoscope system". It has 8 elements with spherical surfaces only. The focal length is 1 to 1.34
mm at f/6.1 to 7.4, with a half field of 67.9 to 41.1 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | d6 | d13 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 6.1 | 67.9 | 10.06 | 1.161 | 1.047 | 0.019237 |
| 2 | 1.34 | 7.4 | 41.1 | 1.89 | 0.12 | 2.088 | 0.019539 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.356 | 1.883 / 40.8 | element 1 |
| 2 | 1.3 | 0.6 | air |  |
| 3 | -1.311 | 0.552 | 1.84666 / 23.8 | element 2 |
| 4 | -1.597 | 0.089 | air |  |
| 5 | 1.315 | 0.379 | 1.7725 / 49.6 | element 3 |
| 6 | 1.585 | d6 | air |  |
| 7 | infinity | 0.082 | air | stop |
| 8 | 2.67 | 0.267 | 1.883 / 40.8 | element 4 |
| 9 | 1.871 | 0.623 | 1.84666 / 23.8 | element 5 |
| 10 | 2.907 | 0.096 | air |  |
| 11 | -12.488 | 0.267 | 1.84666 / 23.8 | element 6 |
| 12 | 1.288 | 0.531 | 1.7725 / 49.6 | element 7 |
| 13 | -1.322 | d13 | air |  |
| 14 | 4.647 | 0.445 | 1.72916 / 54.7 | element 8 |
| 15 | 14.634 | 0.429 | air |  |
| 16 | infinity | 1 | 1.51407 / 73.4 |  |
| 17 | infinity | 0.2 | 1.51 / 63 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 67.9 deg, position 1 | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 1.34 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 41.1 deg, position 2 | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, distance
  to the image, object distance.
- The object distances are not printed; they are computed so that the paraxial magnifications match
  the printed ones.
