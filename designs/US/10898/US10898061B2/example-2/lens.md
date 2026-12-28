# Zoom lens, 8 elements, 1 to 1.39 mm, f/8.1 to 10

- lens: US10898061B2/example-2
- source: US10898061B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.39
- f_number: 8.1 to 10
- half_field_deg: 70.1 to 40
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by HOYA CORPORATION from the patent "Endoscope magnification optical system, endoscope,
and endoscope system". It has 8 elements with spherical surfaces only. The focal length is 1 to 1.39
mm at f/8.1 to 10, with a half field of 70.1 to 40 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | object distance | d6 | d14 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 8.1 | 70.1 | 10.02 | 1.221 | 0.929 | -0.000006 |
| 2 | 1.39 | 10 | 40 | 1.87 | 0.07 | 2.08 | -0.000321 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | 1.883 / 40.8 | element 1 |
| 2 | 1.372 | 0.619 | air |  |
| 3 | -1.251 | 0.613 | 1.80611 / 40.7 | element 2 |
| 4 | -1.565 | 0.044 | air |  |
| 5 | 1.328 | 0.321 | 1.7495 / 35.3 | element 3 |
| 6 | 1.571 | d6 | air |  |
| 7 | infinity | 0.07 | air | stop |
| 8 | 2.643 | 0.263 | 1.95906 / 17.5 | element 4 |
| 9 | 2.469 | 0.044 | air |  |
| 10 | 1.22 | 0.404 | 1.883 / 40.8 | element 5 |
| 11 | 1.202 | 0.302 | air |  |
| 12 | 24.692 | 0.263 | 1.84666 / 23.8 | element 6 |
| 13 | 1.338 | 0.547 | 1.7725 / 49.6 | element 7 |
| 14 | -1.535 | d14 | air |  |
| 15 | 3.81 | 0.35 | 1.72916 / 54.7 | element 8 |
| 16 | 9.976 | 0.47 | air |  |
| 17 | infinity | 0.876 | 1.51407 / 73.4 |  |
| 18 | infinity | 0.263 | 1.51 / 63 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 70.1 deg, position 1 | 1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 1.39 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 40.0 deg, position 2 | 1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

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
