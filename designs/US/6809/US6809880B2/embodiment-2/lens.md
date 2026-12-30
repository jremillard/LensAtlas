# Zoom lens, 10 elements, 29 to 87.11 mm, f/3.5 to 6

- lens: US6809880B2/embodiment-2
- source: US6809880B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 87.11
- f_number: 3.5 to 6
- half_field_deg: 38.3 to 13.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 10 elements with
spherical surfaces only. The focal length is 29 to 87.11 mm at f/3.5 to 6, with a half field of 38.3
to 13.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 11, at the distance s11 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | s11 | d14 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.5 | 38.3 | 34.07 | 6.23 | 4.73 | 7.92 | 36.697608 |
| 2 | 52.83 | 4.5 | 22 | 11.38 | 9.15 | 7.65 | 5 | 52.929052 |
| 3 | 87.11 | 6 | 13.7 | 1.35 | 12.85 | 11.35 | 1.31 | 73.464016 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.839 | 1.2 | 1.60311 / 60.7 | element 1 |
| 2 | 21.083 | 9.05 | air |  |
| 3 | 737.998 | 1.5 | 1.6779 / 55.3 | element 2 |
| 4 | 36.2 | 0.74 | air |  |
| 5 | 30.938 | 3.26 | 1.84666 / 23.8 | element 3 |
| 6 | 50 | d6 | air |  |
| 7 | 25.702 | 4.17 | 1.58913 / 61.2 | element 4 |
| 8 | -55.555 | 0.1 | air |  |
| 9 | 30.938 | 4.34 | 1.51742 / 52.4 | element 5 |
| 10 | -30.938 | 1 | 1.80518 / 25.4 | element 6 |
| 11 | 192.73 | d11 | air |  |
| 12 | -50.204 | 2.5 | 1.80518 / 25.4 | element 7 |
| 13 | -15 | 1 | 1.8061 / 40.9 | element 8 |
| 14 | 52.464 | d14 | air |  |
| 15 | -196.68 | 3.37 | 1.7725 / 49.6 | element 9 |
| 16 | -18.847 | 0.93 | air |  |
| 17 | -14.155 | 1 | 1.80518 / 25.4 | element 10 |
| 18 | -20.872 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.69 | mm | 0.147 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 52.83 | mm | 0.211 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.92 | mm | 0.212 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 87.11 | mm | 0.348 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.46 | mm | 0.294 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 17 is printed as 14.155 and taken as -14.155. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
- Stop: the patent puts it 1.500 in front of surface 12. s11 is calculated from this and d11.
