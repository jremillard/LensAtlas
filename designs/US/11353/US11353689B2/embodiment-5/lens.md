# Camera lens, 14 elements, 80.54 mm, f/1.85

- lens: US11353689B2/embodiment-5
- source: US11353689B2
- example: Embodiment 5, TABLE-US-00009 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 80.54
- f_number: 1.85
- half_field_deg: 19.04
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SZ DJI TECHNOLOGY CO., LTD. from the patent "Lens system, imaging apparatus, and
moving object". It has 14 elements with spherical surfaces only. The focal length is 80.54 mm at
f/1.85, with a half field of 19.04 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.04 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.641 | 4.087 | 1.90525 / 35.04 | element 1 |
| 2 | 137.907 | 1.5 | air |  |
| 3 | 57.904 | 7.5 | 1.883 / 40.76 | element 2 |
| 4 | 102.502 | 0.4 | air |  |
| 5 | 36.069 | 7.571 | 1.53775 / 74.7 | element 3 |
| 6 | 205.098 | 3.5 | 1.738 / 32.33 | element 4 |
| 7 | 27.383 | 6.347 | air |  |
| 8 | 500 | 12.5 | 1.53775 / 74.7 | element 5 |
| 9 | -43.999 | 3.5 | 1.717 / 47.93 | element 6 |
| 10 | -117.867 | 1.214 | air |  |
| 11 | infinity | 3.605 | air | stop in the patent, stop |
| 12 | -56.006 | 1.5 | 1.54072 / 47.23 | element 7 |
| 13 | 96.005 | 9.5 | 1.8515 / 40.78 | element 8 |
| 14 | -62.793 | 1.709 | air |  |
| 15 | -64.876 | 3 | 1.69895 / 30.13 | element 9 |
| 16 | 1152.249 | 9.137 | 1.883 / 40.76 | element 10 |
| 17 | -144.453 | 0.903 | air |  |
| 18 | -469.509 | 4.01 | 1.618 / 63.33 | element 11 |
| 19 | -84.297 | 1.488 | air |  |
| 20 | 148.263 | 8.841 | 1.883 / 40.76 | element 12 |
| 21 | -36.343 | 2.358 | 1.62004 / 36.26 | element 13 |
| 22 | 117.961 | 7.195 | air |  |
| 23 | -35 | 2.5 | 1.54072 / 47.23 | element 14 |
| 24 | -112.159 | 18.7 | air |  |
| 25 | infinity | 1.8 | 1.5168 / 64.2 |  |
| 26 | infinity | 0.5 | air |  |
| 27 | infinity | 0.046307 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 80.54 | mm | 0.322 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 19.04 deg | 27.5 | mm | 0.55 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
