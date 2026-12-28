# Camera lens, 7 elements, 15.361 mm, f/1.65

- lens: US12782696B2/example-4
- source: US12782696B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.361
- f_number: 1.65
- half_field_deg: 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by TAMRON CO., LTD. from the patent "Optical system, imaging device, and moving body".
It has 7 elements with spherical surfaces only. The focal length is 15.361 mm at f/1.65, with a half
field of 17.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.0621 | 1.533 | 1.8042 / 46.5 | element 1 |
| 2 | -1655.6058 | 0.22 | air |  |
| 3 | 11.1051 | 1.897 | 1.7725 / 49.62 | element 2 |
| 4 | 33.3982 | 2.069 | air |  |
| 5 | -88.8186 | 0.6 | 1.69895 / 30.05 | element 3 |
| 6 | 8.6361 | 1.108 | air |  |
| 7 | infinity | 5.017 | air | stop |
| 8 | 11.5135 | 3.987 | 1.618 / 63.39 | element 4 |
| 9 | -32.7094 | 0.22 | air |  |
| 10 | 23.7072 | 5 | 1.881 / 40.14 | element 5 |
| 11 | -10.3589 | 1.794 | 1.75211 / 25.05 | element 6 |
| 12 | -840.8044 | 1.583 | air |  |
| 13 | -7.4582 | 0.6 | 1.5927 / 35.45 | element 7 |
| 14 | -152.2476 | 0.3 | air |  |
| 15 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 16 | infinity | 1 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.607 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.361 | mm | 0.0614 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.566 | mm | 0.0103 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 17.5 deg | 4.847 | mm | 0.0969 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 4.7032): the printed height is that without distortion.
