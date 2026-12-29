# Zoom lens, 10 elements, 29.01 to 86.85 mm, f/4 to 6

- lens: US6822807B2/embodiment-4
- source: US6822807B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.01 to 86.85
- f_number: 4 to 6
- half_field_deg: 37.8 to 13.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 10 elements with
spherical surfaces only. The focal length is 29.01 to 86.85 mm at f/4 to 6, with a half field of
37.8 to 13.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d15 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 29.01 | 4 | 37.8 | 2.81 | 15.47 | 3.72 | 37.979228 |
| 2 | 50 | 5 | 23.2 | 14.66 | 6.64 | 3.11 | 51.427863 |
| 3 | 86.85 | 6 | 13.7 | 33.88 | 1.19 | 2.54 | 63.940813 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.808 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 45.451 | 0.59 | air |  |
| 3 | 49.827 | 6.51 | 1.7725 / 49.6 | element 2 |
| 4 | 1298.844 | d4 | air |  |
| 5 | 58.773 | 1.5 | 1.60311 / 60.7 | element 3 |
| 6 | 13.827 | 6.67 | air |  |
| 7 | -49.069 | 1.3 | 1.804 / 46.6 | element 4 |
| 8 | 29.327 | 0.37 | air |  |
| 9 | 23.437 | 3.01 | 1.80518 / 25.4 | element 5 |
| 10 | 211.349 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 14.977 | 3.55 | 1.651 / 56.2 | element 6 |
| 13 | -267.84 | 1.59 | air |  |
| 14 | -16.323 | 1.5 | 1.80518 / 25.4 | element 7 |
| 15 | -82.655 | d15 | air |  |
| 16 | -168.186 | 4 | 1.60717 / 40.3 | element 8 |
| 17 | -15.887 | 0.62 | air |  |
| 18 | 43.236 | 4.92 | 1.48749 / 70.2 | element 9 |
| 19 | -39.963 | 2.83 | air |  |
| 20 | -11.847 | 1.6 | 1.834 / 37.2 | element 10 |
| 21 | -24.372 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.01 | mm | 0.116 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38 | mm | 0.152 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.46 | mm | 0.206 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 86.85 | mm | 0.347 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.02 | mm | 0.256 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 1 mm in front of surface 11 of the patent. It has its own row here, surface
  11, and the numbers of the surfaces behind it are one higher than in the patent. The space in
  front of it, d10, is 1 mm shorter than printed.
