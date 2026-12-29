# Camera lens, 6 elements, 25.78 mm, f/1.44

- lens: US6449104B2/embodiment-1
- source: US6449104B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.78
- f_number: 1.44
- half_field_deg: 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., LTD from the patent "Gaussian lens". It has 6 elements with
spherical surfaces only. The focal length is 25.78 mm at f/1.44, with a half field of 12.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.62 | 4.19 | 1.80125 / 47.9 | element 1 |
| 2 | -981.39 | 0.08 | air |  |
| 3 | 17.23 | 2.8 | 1.84094 / 43.9 | element 2 |
| 4 | 27.15 | 1.33 | air |  |
| 5 | -173.88 | 0.99 | 1.68422 / 31.1 | element 3 |
| 6 | 10.41 | 4.68 | air |  |
| 7 | infinity | 3.21 | air | stop |
| 8 | -16.04 | 1 | 1.84665 / 23.8 | element 4 |
| 9 | 24.19 | 5.35 | 1.80439 / 39.6 | element 5 |
| 10 | -15.64 | 0.09 | air |  |
| 11 | 23.19 | 2.86 | 1.834 / 37.1 | element 6 |
| 12 | -251.07 | 0 | air |  |
| 13 | infinity | 5 | 1.5168 / 64.2 |  |
| 14 | infinity | 11.245722 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.78 | mm | 0.103 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 11.24 | mm | 0.045 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
