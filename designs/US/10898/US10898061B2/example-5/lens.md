# Zoom lens, 8 elements, 1.37 to 1.75 mm, f/5.8 to 7.1

- lens: US10898061B2/example-5
- source: US10898061B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.37 to 1.75
- f_number: 5.8 to 7.1
- half_field_deg: 74.4 to 43.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by HOYA CORPORATION from the patent "Endoscope magnification optical system, endoscope,
and endoscope system". It has 8 elements with spherical surfaces only. The focal length is 1.37 to
1.75 mm at f/5.8 to 7.1, with a half field of 74.4 to 43.8 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | d5 | d13 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 1.37 | 5.8 | 74.4 | 9.01 | 1.583 | 0.33 | 0.040174 |
| 2 | 1.75 | 7.1 | 43.8 | 2.2 | 0.115 | 1.798 | 0.039765 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.44 | 1.883 / 40.8 | element 1 |
| 2 | 3.125 | 0.592 | air |  |
| 3 | -2.063 | 1.476 | 1.883 / 40.8 | element 2 |
| 4 | -3.4 | 0.33 | 1.7725 / 49.6 | element 3 |
| 5 | -2.596 | d5 | air |  |
| 6 | infinity | 0.088 | air | stop |
| 7 | 1.497 | 0.66 | 1.883 / 40.8 | element 4 |
| 8 | 1.42 | 0.411 | air |  |
| 9 | -3.05 | 0.415 | 1.804 / 46.6 | element 5 |
| 10 | -1.74 | 0.296 | air |  |
| 11 | -9.171 | 0.554 | 1.7725 / 49.6 | element 6 |
| 12 | -1.659 | 0.33 | 1.95906 / 17.5 | element 7 |
| 13 | -3.495 | d13 | air |  |
| 14 | 2.549 | 0.496 | 1.72916 / 54.7 | element 8 |
| 15 | 3.822 | 1.149 | air |  |
| 16 | infinity | 0.7 | 1.51407 / 73.4 |  |
| 17 | infinity | 0.25 | 1.51 / 63 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.37 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 74.4 deg, position 1 | 1.28 | mm | 0.0256 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 1.75 | mm | 0.007 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 43.8 deg, position 2 | 1.28 | mm | 0.0256 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, distance to the image, object distance.
- The object distances are not printed; they are computed so that the paraxial magnifications match
  the printed ones.
- **Doubtful value** `ih_2` (calculated 1.34265): the real chief ray at the close tele position
  lands at 1.343 against the printed 1.28; the patent does not say from which point the half angle
  is measured.
