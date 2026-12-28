# Zoom lens, 8 elements, 1.29 to 1.77 mm, f/9 to 11.2

- lens: US10898061B2/example-1
- source: US10898061B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.29 to 1.77
- f_number: 9 to 11.2
- half_field_deg: 70.7 to 40.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by HOYA CORPORATION from the patent "Endoscope magnification optical system, endoscope,
and endoscope system". It has 8 elements with spherical surfaces only. The focal length is 1.29 to
1.77 mm at f/9 to 11.2, with a half field of 70.7 to 40.6 degrees. The table gives 2 positions.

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
| 1 | 1.29 | 9 | 70.7 | 13.08 | 1.658 | 0.765 | 0.00004 |
| 2 | 1.77 | 11.2 | 40.6 | 2.43 | 0.218 | 2.205 | 0.000072 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.46 | 1.883 / 40.8 | element 1 |
| 2 | 1.812 | 0.801 | air |  |
| 3 | -1.681 | 0.805 | 1.80611 / 40.7 | element 2 |
| 4 | -2.106 | 0.058 | air |  |
| 5 | 1.85 | 0.378 | 1.7495 / 35.3 | element 3 |
| 6 | 2.299 | d6 | air |  |
| 7 | infinity | 0.092 | air | stop |
| 8 | 2.231 | 0.345 | 1.804 / 46.6 | element 4 |
| 9 | 6.668 | 0.058 | air |  |
| 10 | 1.84 | 0.396 | 1.883 / 40.8 | element 5 |
| 11 | 1.365 | 0.416 | air |  |
| 12 | -10.619 | 0.345 | 1.84666 / 23.8 | element 6 |
| 13 | 2.083 | 0.671 | 1.72916 / 54.7 | element 7 |
| 14 | -1.834 | d14 | air |  |
| 15 | 5.034 | 0.46 | 1.72916 / 54.7 | element 8 |
| 16 | 16.258 | 0.779 | air |  |
| 17 | infinity | 1 | 1.51407 / 73.4 |  |
| 18 | infinity | 0.25 | 1.51 / 63 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.29 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 70.7 deg, position 1 | 1.32 | mm | 0.0264 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 1.77 | mm | 0.00708 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 40.6 deg, position 2 | 1.32 | mm | 0.0264 | printed | TABLE-US-00001 or the text next to it |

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
- **Doubtful value** `ih_2` (calculated 1.38378): the real chief ray at the close tele position
  lands at 1.384 against the printed 1.32; the patent does not say from which point the half angle
  is measured.
