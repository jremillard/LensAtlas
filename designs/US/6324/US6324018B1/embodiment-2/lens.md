# Zoom lens, 15 elements, 29.002 to 174.06 mm, f/3.91 to 7.21

- lens: US6324018B1/embodiment-2
- source: US6324018B1
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.002 to 174.06
- f_number: 3.91 to 7.21
- half_field_deg: 38.05 to 6.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 29.002 to 174.06 mm at f/3.91 to 7.21, with a half
field of 38.05 to 6.85 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 29.002 | 3.912 | 38.05 | 0.94 | 22.844 | 7.303 | 36.545565 |
| 2 | 80.165 | 5.881 | 14.6 | 18.165 | 9.025 | 1.711 | 63.378042 |
| 3 | 174.06 | 7.207 | 6.85 | 33.198 | 1.065 | 0.462 | 78.908876 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.587 | 2.6 | 1.84666 / 23.78 | element 1 |
| 2 | 65.473 | 8.25 | 1.48749 / 70.23 | element 2 |
| 3 | -194.182 | 0.2 | air |  |
| 4 | 42.496 | 4.4 | 1.48749 / 70.23 | element 3 |
| 5 | 139.853 | d5 | air |  |
| 6 | 97.585 | 1.5 | 1.7725 / 49.6 | element 4 |
| 7 | 16.151 | 5.406 | air |  |
| 8 | -39.258 | 1.3 | 1.7725 / 49.6 | element 5 |
| 9 | 56.968 | 0.2 | air |  |
| 10 | 33.6 | 3.7 | 1.84666 / 23.78 | element 6 |
| 11 | -56.981 | 1.2 | air |  |
| 12 | -27.687 | 1.3 | 1.7725 / 49.6 | element 7 |
| 13 | -120.737 | d13 | air |  |
| 14 | infinity | 0.65 | air | stop |
| 15 | 55.047 | 2.8 | 1.497 / 81.54 | element 8 |
| 16 | -64.602 | 0.2 | air |  |
| 17 | 49.938 | 2.1 | 1.56384 / 60.67 | element 9 |
| 18 | -376.12 | 1.607 | air |  |
| 19 | -38.597 | 1.25 | 1.84666 / 23.78 | element 10 |
| 20 | -119.336 | d20 | air |  |
| 21 | 32.812 | 4.169 | 1.48749 / 70.23 | element 11 |
| 22 | -161.383 | 8.472 | air |  |
| 23 | 34.934 | 1.65 | 1.72916 / 54.68 | element 12 |
| 24 | 23.81 | 2.045 | air |  |
| 25 | 66.58 | 3.7 | 1.51823 / 58.9 | element 13 |
| 26 | -44.222 | 0.15 | air |  |
| 27 | 38.744 | 5 | 1.54814 / 45.79 | element 14 |
| 28 | -45.77 | 0.969 | air |  |
| 29 | -26.66 | 1.5 | 1.8044 / 39.59 | element 15 |
| 30 | 73.848 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.002 | mm | 0.116 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.191 | mm | 0.149 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 80.165 | mm | 0.321 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 66.088 | mm | 0.264 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 174.06 | mm | 0.696 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 85.109 | mm | 0.34 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints 59.968 for the radius of surface 9 and 1.48719 for the index of element 2. With
  56.968 and 1.48749, the glass with this Abbe number in the rest of the table, the focal length and
  the image distance fit the printed values at all three positions. With the printed numbers they
  are up to 6 % off.
