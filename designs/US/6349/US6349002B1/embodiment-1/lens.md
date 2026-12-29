# Zoom lens, 7 elements, 7.2 to 13.7 mm, f/3.65 to 5.17

- lens: US6349002B1/embodiment-1
- source: US6349002B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 13.7
- f_number: 3.65 to 5.17
- half_field_deg: 30.55 to 16.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system and imaging
apparatus equipped with thereof". It has 7 elements with spherical surfaces only. The focal length
is 7.2 to 13.7 mm at f/3.65 to 5.17, with a half field of 30.55 to 16.52 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 7.2 | 3.65 | 30.545 | 17.49999 | 1.0169 | 3.339828 |
| 2 | 10 | 4.3 | 22.265 | 11.72115 | 4.75965 | 3.339835 |
| 3 | 13.7 | 5.17 | 16.525 | 7.7076 | 9.70568 | 3.339854 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 250.7205 | 2.5 | 1.84666 / 23.8 | element 1 |
| 2 | -33.0184 | 1.1 | 1.713 / 53.9 | element 2 |
| 3 | 11.6616 | d3 | air |  |
| 4 | infinity | 1.8 | air | stop |
| 5 | 23.8807 | 1.7 | 1.72916 / 54.7 | element 3 |
| 6 | -15.9672 | 0.2 | air |  |
| 7 | 5.6032 | 3 | 1.62588 / 35.7 | element 4 |
| 8 | -12.0778 | 1.6 | 1.84666 / 23.8 | element 5 |
| 9 | 4.268 | 1.1 | air |  |
| 10 | -9.4109 | 3.3 | 1.72916 / 54.7 | element 6 |
| 11 | -8.8798 | d11 | air |  |
| 12 | 21.9677 | 2.5 | 1.72916 / 54.7 | element 7 |
| 13 | -21.9677 | 0.5 | air |  |
| 14 | infinity | 3.34 | 1.5168 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.34 | mm | 0.0134 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3.34 | mm | 0.0134 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 13.7 | mm | 0.0548 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.34 | mm | 0.0134 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
