# Zoom lens, 9 elements, 28.8 to 80.64 mm, f/3.54 to 6.97

- lens: US5867325A/embodiment-17
- source: US5867325A
- example: Embodiment 17, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 80.64
- f_number: 3.54 to 6.97
- half_field_deg: 37.54 to 14.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens ranging to wide angles". It has 9
elements with spherical surfaces only. The focal length is 28.8 to 80.64 mm at f/3.54 to 6.97, with
a half field of 37.54 to 14.75 degrees. The table gives 3 positions.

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
| 1 | 28.7999 | 3.54 | 37.54 | 19.8167 | 8.5385 | 13.974905 |
| 2 | 44.7999 | 4.55 | 25.34 | 9.6351 | 5.8152 | 26.704752 |
| 3 | 80.6396 | 6.97 | 14.75 | 1.28 | 3.745 | 52.096734 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -200.6368 | 1.408 | 1.84042 / 43.35 | element 1 |
| 2 | 19.0264 | 3.7715 | air |  |
| 3 | 23.3592 | 3.84 | 1.86074 / 23.01 | element 2 |
| 4 | 45.39 | d4 | air |  |
| 5 | 26.3701 | 3.3959 | 1.48749 / 70.45 | element 3 |
| 6 | -38.9879 | 0.896 | air |  |
| 7 | infinity | 1.92 | air |  |
| 8 | 17.3509 | 2.2934 | 1.6968 / 55.6 | element 4 |
| 9 | 237.2862 | 0.6771 | air |  |
| 10 | -51.0642 | 1.28 | 1.80384 / 33.89 | element 5 |
| 11 | 15.584 | 1.154 | air |  |
| 12 | 17.7135 | 3.0091 | 1.56384 / 60.69 | element 6 |
| 13 | -40.4775 | 0.64 | air |  |
| 14 | infinity | 3.7024 | air | stop |
| 15 | 139.6357 | 1.28 | 1.79668 / 45.37 | element 7 |
| 16 | 29.8436 | d16 | air |  |
| 17 | 160.1058 | 4.7692 | 1.64831 / 33.75 | element 8 |
| 18 | -21.5588 | 2.9224 | air |  |
| 19 | -12.9247 | 1.28 | 1.7481 / 52.3 | element 9 |
| 20 | -55.8002 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7999 | mm | 0.115 | printed | lens table of Embodiment 17 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.9748 | mm | 0.0559 | printed | lens table of Embodiment 17 in text.md |
| f_2 | focal length | position 2 | 44.7999 | mm | 0.179 | printed | lens table of Embodiment 17 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.7046 | mm | 0.107 | printed | lens table of Embodiment 17 in text.md |
| f_3 | focal length | position 3 | 80.6396 | mm | 0.323 | printed | lens table of Embodiment 17 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.0958 | mm | 0.208 | printed | lens table of Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
