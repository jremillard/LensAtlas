# Camera lens, 7 elements, 51.55 mm, f/1.4

- lens: US7808723B2/embodiment-3-lens-table-4
- source: US7808723B2
- example: Embodiment 3 lens table 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.55
- f_number: 1.4
- half_field_deg: 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Hoya Corporation from the patent "Photographic lens system and electronic imaging
device using the same". It has 7 elements with spherical surfaces only. The focal length is 51.55 mm
at f/1.4, with a half field of 15.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 7.73 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.367 | 5.09 | 1.7725 / 49.6 | element 1 |
| 2 | 241.284 | 0.15 | air |  |
| 3 | 27.126 | 4.14 | 1.83481 / 42.7 | element 2 |
| 4 | 40.784 | 1.38 | air |  |
| 5 | 68.568 | 2.19 | 1.64769 / 33.8 | element 3 |
| 6 | 17.678 | 15.55 | air |  |
| 7 | -18.632 | 2.1 | 1.80518 / 25.4 | element 4 |
| 8 | 831.348 | 6.34 | 1.757 / 47.8 | element 5 |
| 9 | -34.089 | 0.12 | air |  |
| 10 | -79.308 | 4.17 | 1.883 / 40.8 | element 6 |
| 11 | -30.662 | 0.15 | air |  |
| 12 | 127.031 | 3 | 1.804 / 46.6 | element 7 |
| 13 | -127.031 | 38.507324 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.55 | mm | 0.206 | printed | lens table of Embodiment 3 lens table 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 38.5 | mm | 0.154 | printed | lens table of Embodiment 3 lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
