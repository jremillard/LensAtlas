# Lens with several focus positions, 8 elements, 85.29 to 84.98 mm, f/2.9

- lens: US6552857B2/embodiment-16
- source: US6552857B2
- example: Embodiment 16, in text.md
- type: lens with several focus positions
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 85.29 to 84.98
- f_number: 2.9
- half_field_deg: 14.04 to 13.95
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by PENTAX Corporation from the patent "Soft-focus lens system".
It has 8 elements with spherical surfaces only. The focal length is 85.29 to 84.98 mm at f/2.9, with
a half field of 14.04 to 13.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 85.29 | 2.9 | 14.04 | 7.67 | 16.69 | 1.91 | 39.006957 |
| 2 | 84.83 | 2.9 | 14.19 | 7.67 | 4.3 | 3.57 | 49.727561 |
| 3 | 84.98 | 2.9 | 13.95 | 1.53 | 16.69 | 1.91 | 39.016473 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.471 | 6.85 | 1.5924 / 68.3 | element 1 |
| 2 | -199.032 | 0.64 | air |  |
| 3 | 45.274 | 5 | 1.497 / 81.6 | element 2 |
| 4 | 74.061 | 6.26 | air |  |
| 5 | -54.503 | 2.2 | 1.62588 / 35.7 | element 3 |
| 6 | 60.762 | d6 | air |  |
| 7 | infinity | 1.57 | air | stop |
| 8 | -391.546 | 1 | 1.53172 / 48.9 | element 4 |
| 9 | 69.575 | 3.11 | air |  |
| 10 | -43.41 | 2.92 | 1.7725 / 49.6 | element 5 |
| 11 | -32.903 | 0.1 | air |  |
| 12 | 52.896 | 4.63 | 1.5924 / 68.3 | element 6 |
| 13 | -71.126 | d13 | air |  |
| 14 | -129.102 | 4.22 | 1.7725 / 49.6 | element 7 |
| 15 | -31.271 | d15 | air |  |
| 16 | -27.022 | 1.7 | 1.67003 / 47.3 | element 8 |
| 17 | 619.349 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 85.29 | mm | 0.341 | printed | lens table of Embodiment 16 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 16 in text.md |
| f_2 | focal length | position 2 | 84.83 | mm | 0.339 | printed | lens table of Embodiment 16 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.7 | mm | 0.199 | printed | lens table of Embodiment 16 in text.md |
| f_3 | focal length | position 3 | 84.98 | mm | 0.34 | printed | lens table of Embodiment 16 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.01 | mm | 0.156 | printed | lens table of Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 1.57 mm in front of surface 7 of the patent. It has its own row here,
  surface 7, and the numbers of the surfaces behind it are one higher than in the patent. The space
  in front of it, d6, is 1.57 mm shorter than printed.
