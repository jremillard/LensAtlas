# Zoom lens, 11 elements, 102.5 to 290 mm, f/4.8 to 6

- lens: US6483649B2/embodiment-1
- source: US6483649B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102.5 to 290
- f_number: 4.8 to 6
- half_field_deg: 11.8 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 11
elements with spherical surfaces only. The focal length is 102.5 to 290 mm at f/4.8 to 6, with a
half field of 11.8 to 4.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d21 |
|---|---|---|---|---|---|---|
| 1 | 102.5 | 4.8 | 11.8 | 15.326 | 21.97 | 48.811926 |
| 2 | 160 | 5.3 | 7.5 | 38.518 | 14.541 | 56.238641 |
| 3 | 290 | 6 | 4.2 | 59.068 | 1.904 | 68.876799 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 156.5 | 5.41 | 1.48749 / 70.2 | element 1 |
| 2 | -288.139 | 0.15 | air |  |
| 3 | 81.063 | 1.9 | 1.80518 / 25.4 | element 2 |
| 4 | 56.405 | 0.15 | air |  |
| 5 | 57.15 | 6.33 | 1.48749 / 70.2 | element 3 |
| 6 | 205 | d6 | air |  |
| 7 | 540 | 1.4 | 1.744 / 44.8 | element 4 |
| 8 | 18.14 | 5.2 | 1.80518 / 25.4 | element 5 |
| 9 | 57.15 | 2.68 | air |  |
| 10 | -52.78 | 1.3 | 1.804 / 46.6 | element 6 |
| 11 | 149.38 | d11 | air |  |
| 12 | infinity | 0.75 | air | stop in the patent, stop |
| 13 | 76.53 | 3.73 | 1.6516 / 58.5 | 12 in the patent, element 7 |
| 14 | -76.53 | 0.1 | air | 13 in the patent |
| 15 | 36.45 | 5.44 | 1.51633 / 64.1 | 14 in the patent, element 8 |
| 16 | -54.532 | 1.3 | 1.84666 / 23.8 | 15 in the patent, element 9 |
| 17 | 784 | 42.48 | air | 16 in the patent |
| 18 | 66.762 | 2.5 | 1.78472 / 25.7 | 17 in the patent, element 10 |
| 19 | -334.41 | 3.93 | air | 18 in the patent |
| 20 | -30.621 | 1.2 | 1.804 / 46.6 | 19 in the patent, element 11 |
| 21 | -224.4 | d21 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.5 | mm | 0.41 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 48.81 | mm | 0.195 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 160 | mm | 0.64 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.24 | mm | 0.225 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 290 | mm | 1.16 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 68.88 | mm | 0.276 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
