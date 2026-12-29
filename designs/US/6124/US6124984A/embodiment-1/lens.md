# Camera lens, 7 elements, 6.15 to 17.5 mm, f/3.89 to 7.13

- lens: US6124984A/embodiment-1
- source: US6124984A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.15 to 17.5
- f_number: 3.89 to 7.13
- half_field_deg: 26.86 to 10.21
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Variable magnification optical zoom lens
system". It has 7 elements with spherical surfaces only. The focal length is 6.15 to 17.5 mm at
f/3.89 to 7.13, with a half field of 26.86 to 10.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 6.15 | 3.89 | 26.86 | 11.9077 | 1.8955 | 0.999684 |
| 2 | 12 | 5.57 | 14.34 | 3.5586 | 7.6207 | 0.999523 |
| 3 | 17.5 | 7.13 | 10.21 | 0.8 | 13.0033 | 0.999573 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 473.7284 | 0.8 | 1.713 / 53.93 | element 1 |
| 2 | 7.5834 | 1.5 | 1.84666 / 23.83 | element 2 |
| 3 | 10.7996 | d3 | air |  |
| 4 | 4.4943 | 1.05 | 1.6516 / 58.44 | element 3 |
| 5 | 17.4628 | 0.1 | air |  |
| 6 | 5.2089 | 1.05 | 1.62041 / 60.35 | element 4 |
| 7 | 758.6627 | 0.3 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | -5.1845 | 0.8 | 1.79504 / 28.56 | element 5 |
| 10 | 3.8581 | 1.146 | air |  |
| 11 | 20.6146 | 1.4 | 1.744 / 45 | element 6 |
| 12 | -8.1272 | d12 | air |  |
| 13 | 15.6141 | 1.5 | 1.7725 / 49.61 | element 7 |
| 14 | -14.226 | 0.5 | air |  |
| 15 | infinity | 3.05 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.15 | mm | 0.0246 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 17.5 | mm | 0.07 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 3, 12 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
