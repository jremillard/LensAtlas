# Zoom lens, 7 elements, 7.2 to 13.7 mm, f/3.75 to 5.19

- lens: US6349002B1/embodiment-4
- source: US6349002B1
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 13.7
- f_number: 3.75 to 5.19
- half_field_deg: 30.43 to 16.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system and imaging
apparatus equipped with thereof". It has 7 elements with spherical surfaces only. The focal length
is 7.2 to 13.7 mm at f/3.75 to 5.19, with a half field of 30.43 to 16.5 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d3 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 7.2 | 3.75 | 30.43 | 18.26391 | 1.27726 | 4.064684 |
| 2 | 10 | 4.37 | 22.235 | 12.23308 | 5.09356 | 4.064788 |
| 3 | 13.7 | 5.19 | 16.5 | 8.04485 | 10.13655 | 4.064934 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.9002 | 2.2 | 1.84666 / 23.8 | element 1 |
| 2 | 205.6622 | 1 | 1.713 / 53.9 | element 2 |
| 3 | 9.3717 | d3 | air |  |
| 4 | infinity | 0.8 | air | stop |
| 5 | 26.6714 | 1.4 | 1.62374 / 47.1 | element 3 |
| 6 | -11.3111 | 0.1 | air |  |
| 7 | 5.2072 | 1.4 | 1.65844 / 50.8 | element 4 |
| 8 | 12.944 | 1.2 | air |  |
| 9 | -24.391 | 1 | 1.84666 / 23.8 | element 5 |
| 10 | 5.4385 | 0.8 | air |  |
| 11 | -8.564 | 1.8 | 1.744 / 45 | element 6 |
| 12 | -6.2853 | d12 | air |  |
| 13 | 15.0853 | 2.8 | 1.58913 / 61.1 | element 7 |
| 14 | -27.7208 | 0.5 | air |  |
| 15 | infinity | 3.34 | 1.5168 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.065 | mm | 0.0163 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.065 | mm | 0.0163 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 13.7 | mm | 0.0548 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.065 | mm | 0.0163 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
