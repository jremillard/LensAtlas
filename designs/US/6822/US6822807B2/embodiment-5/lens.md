# Zoom lens, 10 elements, 29.02 to 86.85 mm, f/4 to 6

- lens: US6822807B2/embodiment-5
- source: US6822807B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.02 to 86.85
- f_number: 4 to 6
- half_field_deg: 37.8 to 13.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 10 elements with
spherical surfaces only. The focal length is 29.02 to 86.85 mm at f/4 to 6, with a half field of
37.8 to 13.6 degrees. The table gives 3 positions.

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
| 1 | 29.02 | 4 | 37.8 | 2.81 | 15.24 | 3.09 | 38.018575 |
| 2 | 50 | 5 | 23.1 | 14.72 | 6.44 | 2.5 | 51.594116 |
| 3 | 86.85 | 6 | 13.6 | 34.49 | 1.01 | 2 | 64.455175 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.715 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 48.416 | 0.56 | air |  |
| 3 | 53.139 | 6.3 | 1.7725 / 49.6 | element 2 |
| 4 | 3415.651 | d4 | air |  |
| 5 | 50.294 | 1.5 | 1.60311 / 60.7 | element 3 |
| 6 | 13.937 | 6.98 | air |  |
| 7 | -36.841 | 1.3 | 1.804 / 46.6 | element 4 |
| 8 | 25.685 | 0.1 | air |  |
| 9 | 21.793 | 3.3 | 1.7552 / 27.5 | element 5 |
| 10 | -213.53 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 14.659 | 3.6 | 1.6516 / 58.5 | element 6 |
| 13 | -164.929 | 1.65 | air |  |
| 14 | -15.914 | 1.5 | 1.80518 / 25.4 | element 7 |
| 15 | -95.389 | d15 | air |  |
| 16 | -274.914 | 4.5 | 1.60717 / 40.3 | element 8 |
| 17 | -15.596 | 1.51 | air |  |
| 18 | 50.089 | 3.44 | 1.48749 / 70.2 | element 9 |
| 19 | -30.085 | 2.46 | air |  |
| 20 | -11.818 | 1.6 | 1.83481 / 42.7 | element 10 |
| 21 | -27.495 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.02 | mm | 0.116 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38 | mm | 0.152 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.56 | mm | 0.206 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 86.85 | mm | 0.347 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.4 | mm | 0.258 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 1 mm in front of surface 11 of the patent. It has its own row here, surface
  11, and the numbers of the surfaces behind it are one higher than in the patent. The space in
  front of it, d10, is 1 mm shorter than printed.
