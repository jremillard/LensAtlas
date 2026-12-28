# Camera lens, 9 elements, 36.04 mm, f/1.4

- lens: US10281735B2/embodiment-5
- source: US10281735B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.04
- f_number: 1.4
- half_field_deg: 20.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
incorporating the same". It has 9 elements with spherical surfaces only. The focal length is 36.04
mm at f/1.4, with a half field of 20.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 2 | infinity | 0.5 | air |  |
| 3 | 34.866 | 3.5 | 1.7725 / 49.6 | element 1 |
| 4 | 480.762 | 0.15 | air |  |
| 5 | 20.295 | 3.58 | 1.83481 / 42.7 | element 2 |
| 6 | 37.308 | 0.92 | air |  |
| 7 | 74.198 | 1.65 | 1.68893 / 31.1 | element 3 |
| 8 | 13.79 | 5.97 | air |  |
| 9 | infinity | 4.54 | air | stop |
| 10 | -13.103 | 1.56 | 1.72825 / 28.5 | element 4 |
| 11 | -90.888 | 4.29 | 1.59282 / 68.6 | element 5 |
| 12 | -17.956 | 0.15 | air |  |
| 13 | -195.138 | 2.88 | 1.883 / 40.8 | element 6 |
| 14 | -26.616 | 0.15 | air |  |
| 15 | 40.874 | 1.41 | 1.804 / 46.6 | element 7 |
| 16 | 53.62 | 1.8 | air |  |
| 17 | 77.083 | 2.97 | 1.58913 / 61.1 | element 8 |
| 18 | -43.43 | 1.69 | air |  |
| 19 | -35.296 | 1.06 | 1.53172 / 48.8 | element 9 |
| 20 | 117.415 | 18.3 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.04 | mm | 0.144 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 18.3 | mm | 0.0732 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 20.8 deg | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
