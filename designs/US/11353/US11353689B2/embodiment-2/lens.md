# Camera lens, 15 elements, 80.04 mm, f/1.95

- lens: US11353689B2/embodiment-2
- source: US11353689B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 80.04
- f_number: 1.95
- half_field_deg: 19.12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SZ DJI TECHNOLOGY CO., LTD. from the patent "Lens system, imaging apparatus, and
moving object". It has 15 elements with spherical surfaces only. The focal length is 80.04 mm at
f/1.95, with a half field of 19.12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1000 | 3.5 | 1.738 / 32.33 | element 1 |
| 2 | 40.384 | 12 | 1.9165 / 31.6 | element 2 |
| 3 | 409.202 | 0.3 | air |  |
| 4 | 56.277 | 6.189 | 1.90525 / 35.04 | element 3 |
| 5 | 139.699 | 0.3 | air |  |
| 6 | 34.463 | 7.958 | 1.53775 / 74.7 | element 4 |
| 7 | -1013.557 | 4 | 1.85025 / 32.27 | element 5 |
| 8 | 28 | 4.002 | air |  |
| 9 | 149.479 | 5.783 | 1.53775 / 74.7 | element 6 |
| 10 | -42.25 | 3 | 1.6393 / 44.87 | element 7 |
| 11 | -1000 | 4.806 | air |  |
| 12 | infinity | 6.668 | air | stop in the patent, stop |
| 13 | -45.455 | 1.3 | 1.51742 / 52.43 | element 8 |
| 14 | 165.54 | 6.244 | 1.72915 / 54.68 | element 9 |
| 15 | -70.579 | 0.719 | air |  |
| 16 | -127.007 | 1.5 | 1.5927 / 35.31 | element 10 |
| 17 | 125.479 | 8.5 | 1.90525 / 35.04 | element 11 |
| 18 | -111.16 | 0.3 | air |  |
| 19 | 656.158 | 3.53 | 1.497 / 81.54 | element 12 |
| 20 | -164.512 | 1.192 | air |  |
| 21 | 175.029 | 13 | 1.90525 / 35.04 | element 13 |
| 22 | -33.684 | 2.728 | 1.6727 / 32.1 | element 14 |
| 23 | 143.905 | 6.974 | air |  |
| 24 | -35.325 | 2.5 | 1.69895 / 30.13 | element 15 |
| 25 | -67.5258 | 18.7 | air |  |
| 26 | infinity | 1.8 | 1.5168 / 64.2 |  |
| 27 | infinity | 0.5 | air |  |
| 28 | infinity | 0.06713 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 80.04 | mm | 0.32 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 19.12 deg | 27.5 | mm | 0.55 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
