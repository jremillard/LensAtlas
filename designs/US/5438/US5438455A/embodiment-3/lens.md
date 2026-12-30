# Camera lens, 10 elements, 490 mm, f/4.08

- lens: US5438455A/embodiment-3
- source: US5438455A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 490
- f_number: 4.08
- half_field_deg: not given
- magnification: -0.1113
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Internal focus telephoto lens for an auto focus
camera". It has 10 elements with spherical surfaces only. The focal length is 490 mm at f/4.08.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 5092.34 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 179.425 | 17.1 | 1.49782 / 82.6 | element 1 |
| 2 | -529.091 | 0.3 | air |  |
| 3 | 163.531 | 14.1 | 1.49782 / 82.6 | element 2 |
| 4 | -2301.908 | 3.5 | air |  |
| 5 | -721.003 | 6.2 | 1.7495 / 35.2 | element 3 |
| 6 | 333.98 | 65.8 | air |  |
| 7 | 129.628 | 4.7 | 1.6968 / 55.6 | element 4 |
| 8 | 58.509 | 15 | 1.59319 / 67.9 | element 5 |
| 9 | 230.175 | 7.5309 | air |  |
| 10 | -2322.024 | 3.7 | 1.5168 / 64.1 | element 6 |
| 11 | 118.408 | 12.9 | air |  |
| 12 | -304.262 | 5.5 | 1.84666 / 23.8 | element 7 |
| 13 | -90.946 | 3.3 | 1.6935 / 53.8 | element 8 |
| 14 | 136.918 | 15.9293 | air |  |
| 15 | 437.377 | 7.5 | 1.49782 / 82.6 | element 9 |
| 16 | -84.574 | 4 | 1.68893 / 31.1 | element 10 |
| 17 | -117.15 | 92.2 | air |  |
| 18 | infinity | 2 | 1.5168 / 64.1 |  |
| 19 | infinity | 170.707 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 490 | mm | 1.96 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 116.1735 | mm | 0.465 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.1113, like the distance of the
  image.
- The space after surface 9, 14 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
