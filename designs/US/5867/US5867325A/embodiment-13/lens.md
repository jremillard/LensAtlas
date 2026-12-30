# Zoom lens, 10 elements, 28.8 to 80.64 mm, f/3.55 to 7.03

- lens: US5867325A/embodiment-13
- source: US5867325A
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 80.64
- f_number: 3.55 to 7.03
- half_field_deg: 37.67 to 14.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens ranging to wide angles". It has 10
elements with spherical surfaces only. The focal length is 28.8 to 80.64 mm at f/3.55 to 7.03, with
a half field of 37.67 to 14.82 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d16 | d20 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.55 | 37.67 | 19.6515 | 8.2689 | 12.543962 |
| 2 | 44.8 | 4.52 | 25.6 | 9.7382 | 4.7129 | 26.373073 |
| 3 | 80.64 | 7.03 | 14.82 | 1.28 | 2.432 | 52.315211 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -123.6917 | 1.408 | 1.84042 / 43.35 | element 1 |
| 2 | 20.4097 | 3.712 | air |  |
| 3 | 24.1357 | 3.84 | 1.80458 / 25.5 | element 2 |
| 4 | 53.427 | d4 | air |  |
| 5 | 25.4859 | 5.248 | 1.6228 / 57.03 | element 3 |
| 6 | -27.0629 | 1.024 | 1.86074 / 23.01 | element 4 |
| 7 | -46.7967 | 2.432 | air |  |
| 8 | 15.37 | 2.944 | 1.67025 / 57.53 | element 5 |
| 9 | 82.367 | 0.512 | air |  |
| 10 | -90.5145 | 1.024 | 1.84042 / 43.35 | element 6 |
| 11 | 15.7943 | 0.64 | air |  |
| 12 | 22.8763 | 5.12 | 1.60311 / 60.64 | element 7 |
| 13 | -43.0867 | 0.64 | air |  |
| 14 | infinity | 2.816 | air | stop |
| 15 | -78.1088 | 1.152 | 1.77279 / 49.45 | element 8 |
| 16 | 70.9341 | d16 | air |  |
| 17 | -150.1146 | 3.328 | 1.61293 / 36.98 | element 9 |
| 18 | -20.398 | 2.56 | air |  |
| 19 | -11.9349 | 1.28 | 1.77279 / 49.45 | element 10 |
| 20 | -29.0633 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 13 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.544 | mm | 0.0502 | printed | lens table of Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 44.8 | mm | 0.179 | printed | lens table of Embodiment 13 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.3731 | mm | 0.105 | printed | lens table of Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 80.64 | mm | 0.323 | printed | lens table of Embodiment 13 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.3153 | mm | 0.209 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Corrected misprint:** the thickness of surface 17 is 3.328, not 2.328; the patent prints 2.3280.
  With 3.328 all three focal lengths, all three back focuses and the focal length of the third lens
  group (-110.6777) come out as printed, to the last digit. As printed the back focuses are 0.6 to
  0.9 mm off. No other single digit of the table does this.
