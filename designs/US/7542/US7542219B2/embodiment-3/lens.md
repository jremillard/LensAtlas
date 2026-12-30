# Camera lens, 6 elements, 67.98 mm, f/2.5

- lens: US7542219B2/embodiment-3
- source: US7542219B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 67.98
- f_number: 2.5
- half_field_deg: 12.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Hoya Corporation from the patent "Intermediate telephoto lens system". It has 6
elements with spherical surfaces only. The focal length is 67.98 mm at f/2.5, with a half field of
12.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 6.324 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.656 | 4.42 | 1.6968 / 55.5 | element 1 |
| 2 | 117.289 | 0.1 | air |  |
| 3 | 19.388 | 4.05 | 1.6968 / 55.5 | element 2 |
| 4 | 33.751 | 3.98 | air |  |
| 5 | 40.398 | 1.16 | 1.78517 / 25.7 | element 3 |
| 6 | 13.144 | 9.09 | air |  |
| 7 | -24.905 | 1 | 1.6984 / 32 | element 4 |
| 8 | -132.229 | 1.78 | 1.52814 / 57.8 | element 5 |
| 9 | -42.826 | 2.48 | air |  |
| 10 | 107.827 | 2.63 | 1.7594 / 28.9 | element 6 |
| 11 | -45.857 | 37.855174 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 67.98 | mm | 0.272 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.82 | mm | 0.151 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
