# Wide-angle lens, 11 elements, 14.4 mm, f/2.9

- lens: US7116499B2/embodiment-3
- source: US7116499B2
- example: Embodiment 3, in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.4
- f_number: 2.9
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PENTAX Corporation from the patent "Wide-angle lens system". It has 11 elements
with spherical surfaces only. The focal length is 14.4 mm at f/2.9, with a half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.6 behind surface 15, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.486 | 2.2 | 1.7725 / 49.6 | element 1 |
| 2 | 22.701 | 8.05 | air |  |
| 3 | 69.096 | 1.7 | 1.7725 / 49.6 | element 2 |
| 4 | 27.862 | 5.65 | air |  |
| 5 | 239.414 | 5.3 | 1.7847 / 26.3 | element 3 |
| 6 | -64.56 | 7.99 | air |  |
| 7 | 55.641 | 1.44 | 1.713 / 53.9 | element 4 |
| 8 | 22.697 | 6.64 | 1.51633 / 64.1 | element 5 |
| 9 | -33.213 | 0.11 | air |  |
| 10 | 25.92 | 1 | 1.804 / 46.6 | element 6 |
| 11 | 9.065 | 2.57 | air |  |
| 12 | 29.862 | 4 | 1.7847 / 26.3 | element 7 |
| 13 | -121.22 | 1.62 | air |  |
| 14 | -14.49 | 6 | 1.48749 / 70.2 | element 8 |
| 15 | -13.318 | 4.84 | air |  |
| 16 | -32.744 | 5 | 1.7847 / 26.3 | element 9 |
| 17 | 40.203 | 0.97 | air |  |
| 18 | 139.711 | 4.11 | 1.497 / 81.6 | element 10 |
| 19 | -15.419 | 0.1 | air |  |
| 20 | 103.826 | 3.88 | 1.48749 / 70.2 | element 11 |
| 21 | -20.796 | 36.152755 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.4 | mm | 0.0576 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 36.15 | mm | 0.145 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
