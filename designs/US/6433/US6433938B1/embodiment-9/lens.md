# Zoom lens, 13 elements, 28.972 to 135.21 mm, f/4.75 to 7.15

- lens: US6433938B1/embodiment-9
- source: US6433938B1
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.972 to 135.21
- f_number: 4.75 to 7.15
- half_field_deg: 38.25 to 8.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 13 elements and
one aspheric surface. The focal length is 28.972 to 135.21 mm at f/4.75 to 7.15, with a half field
of 38.25 to 8.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 28.972 | 4.752 | 38.25 | 0.9 | 17.238 | 6.642 | 41.521481 |
| 2 | 62.227 | 5.991 | 18.45 | 14.434 | 8.57 | 2.995 | 57.416608 |
| 3 | 135.21 | 7.15 | 8.75 | 26.247 | 0.761 | 0.819 | 71.69622 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.286 | 2.7 | 1.80518 / 25.42 | element 1 |
| 2 | 44.313 | 7 | 1.48749 / 70.23 | element 2 |
| 3 | -486.799 | 0.2 | air |  |
| 4 | 38.783 | 4.8 | 1.65844 / 50.88 | element 3 |
| 5 | 189.121 | d5 | air |  |
| 6 | 346.854 | 1.6 | 1.7725 / 49.6 | element 4 |
| 7 | 14.581 | 4.3 | air |  |
| 8 | -83.457 | 1.55 | 1.72916 / 54.68 | element 5 |
| 9 | 25.335 | 0.15 | air |  |
| 10 | 20.816 | 3.45 | 1.84666 / 23.78 | element 6 |
| 11 | -331.085 | 0.9 | air |  |
| 12 | -39.77 | 1.3 | 1.7725 / 49.6 | element 7 |
| 13 | -966.613 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 21.806 | 2.8 | 1.48749 / 70.23 | element 8 |
| 16 | -64.815 | 0.2 | air |  |
| 17 | 38.125 | 2.8 | 1.48749 / 70.23 | element 9 |
| 18 | -237.613 | 0.8 | air |  |
| 19 | -26.123 | 1.54 | 1.80809 / 22.76 | element 10 |
| 20 | -70.981 | d20 | air |  |
| 21 | 36.677 | 5 | 1.51633 / 64.14 | element 11 |
| 22 | -29.757 | 3.913 | air |  |
| 23 | -169.606 | 0.05 | 1.52288 / 52.5 | element 12, asphere |
| 24 | -100 | 1.65 | 1.7859 / 44.2 | element 13 |
| 25 | 54.197 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | -6.836E-05 | -6.8001E-08 | -2.5352E-09 | 1.6368E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.972 | mm | 0.116 | printed | lens table of Embodiment 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.519 | mm | 0.166 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 62.227 | mm | 0.249 | printed | lens table of Embodiment 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.411 | mm | 0.23 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 135.21 | mm | 0.541 | printed | lens table of Embodiment 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 71.684 | mm | 0.287 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 23, A6. The table gives 6.8001E-08, and this file uses -6.8001E-08
  (another sign). Of all changes of one number it makes the picture sharpest: the blur on the axis
  is about 6 times smaller, and over the field about 9 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 18 is printed as 237.613 and taken as -237.613. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
