# Camera lens, 4 elements, 4.57 mm, f/2.83

- lens: US7548385B2/embodiment-5
- source: US7548385B2
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.57
- f_number: 2.83
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Hoya Corporation from the patent "Wide-angle lens system". It has 4 elements with
spherical surfaces only. The focal length is 4.57 mm at f/2.83, with a half field of 36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.78 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.758 | 1.3 | 1.62041 / 60.3 | element 1 |
| 2 | 3.662 | 8.62 | air |  |
| 3 | -13.463 | 2.6 | 1.788 / 47.4 | element 2 |
| 4 | -7.696 | 2.74 | air |  |
| 5 | 9.275 | 4.64 | 1.62041 / 60.3 | element 3 |
| 6 | -4.607 | 0.06 | air |  |
| 7 | -4.534 | 1 | 1.92286 / 21.3 | element 4 |
| 8 | -9.622 | 8.892378 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.57 | mm | 0.0183 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 8.89 | mm | 0.0356 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
