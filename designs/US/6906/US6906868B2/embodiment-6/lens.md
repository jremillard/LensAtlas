# Zoom lens, 5 elements, 5.9 to 11 mm, f/3.1 to 4.4

- lens: US6906868B2/embodiment-6
- source: US6906868B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.9 to 11
- f_number: 3.1 to 4.4
- half_field_deg: 32.2 to 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 5 elements with
spherical surfaces only. The focal length is 5.9 to 11 mm at f/3.1 to 4.4, with a half field of 32.2
to 17.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 5.9 | 3.1 | 32.2 | 17.97 | 2.57 | 0.011734 |
| 2 | 8 | 3.6 | 23.7 | 12.99 | 4.44 | 0.012135 |
| 3 | 11 | 4.4 | 17.4 | 9.17 | 7.1 | 0.01941 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.081 | 0.8 | 1.6779 / 55.3 | element 1 |
| 2 | 7.723 | d2 | air |  |
| 3 | infinity | 1.43 | air | stop |
| 4 | 8.218 | 1.66 | 1.863 / 41.5 | element 2 |
| 5 | -97.675 | 1.33 | air |  |
| 6 | 8.004 | 2.85 | 1.70154 / 41.2 | element 3 |
| 7 | -3.311 | 1.24 | 1.80518 / 25.4 | element 4 |
| 8 | 4.248 | d8 | air |  |
| 9 | 11.215 | 2.04 | 1.834 / 37.2 | element 5 |
| 10 | -89.227 | 2.33 | air |  |
| 11 | infinity | 1 | 1.51633 / 64.1 |  |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 8 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 11 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 1.43 mm in front of surface 3 of the patent. It has its own row here,
  surface 3, and the numbers of the surfaces behind it are one higher than in the patent. The space
  in front of it, d2, is 1.43 mm shorter than printed.
