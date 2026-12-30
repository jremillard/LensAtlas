# Zoom lens, 7 elements, 36.03 to 68 mm, f/4.2 to 5.9

- lens: US5546232A/embodiment-2
- source: US5546232A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.03 to 68
- f_number: 4.2 to 5.9
- half_field_deg: 32.2 to 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Two-group zoom lens". It has 7
elements with spherical surfaces only. The focal length is 36.03 to 68 mm at f/4.2 to 5.9, with a
half field of 32.2 to 17.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 |
|---|---|---|---|---|---|
| 1 | 36.03 | 4.2 | 32.2 | 28.63 | 42.440816 |
| 2 | 50 | 4.9 | 23.4 | 13.65 | 51.36525 |
| 3 | 68 | 5.9 | 17.4 | 3.41 | 62.897076 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.069 | 2 | 1.795 / 45.3 | element 1 |
| 2 | 17.554 | 6.46 | air |  |
| 3 | -71.175 | 1.6 | 1.804 / 46.6 | element 2 |
| 4 | -137.63 | 0.5 | air |  |
| 5 | 22.681 | 2.63 | 1.80518 / 25.4 | element 3 |
| 6 | 29.26 | d6 | air |  |
| 7 | infinity | 1.21 | air | stop in the patent, stop |
| 8 | 42.968 | 1.21 | 1.71299 / 53.9 | 7 in the patent, element 4 |
| 9 | -101.85 | 0.1 | air | 8 in the patent |
| 10 | 19.444 | 8.42 | 1.6968 / 56.5 | 9 in the patent, element 5 |
| 11 | -22.971 | 1.5 | 1.834 / 37.2 | 10 in the patent, element 6 |
| 12 | 15.854 | 3.66 | air | 11 in the patent |
| 13 | -51.274 | 2.35 | 1.64328 / 47.9 | 12 in the patent, element 7 |
| 14 | -23.543 | d14 | air | 13 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.03 | mm | 0.144 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.34 | mm | 0.169 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.32 | mm | 0.205 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 62.89 | mm | 0.252 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
