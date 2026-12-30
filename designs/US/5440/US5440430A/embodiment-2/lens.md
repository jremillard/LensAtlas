# Zoom lens, 12 elements, 72.096 to 204 mm, f/4.6

- lens: US5440430A/embodiment-2
- source: US5440430A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.096 to 204
- f_number: 4.6
- half_field_deg: 17.36 to 5.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Five-element telescopic zooming lens". It has 12
elements with spherical surfaces only. The focal length is 72.096 to 204 mm at f/4.6, with a half
field of 17.36 to 5.86 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d16 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.096 | 4.6 | 17.36 | 4.131 | 33.5805 | 3.0465 | 27.7833 | 38.365181 |
| 2 | 121.3 | 4.6 | not given | 30.025 | 16.4476 | 13.7545 | 21.911 | 44.237755 |
| 3 | 204.0004 | 4.6 | 5.86 | 61.5658 | 5.6836 | 6.3285 | 0.6221 | 65.525076 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 204.607 | 2.4 | 1.80458 / 25.5 | element 1 |
| 2 | 89.992 | 5.35 | 1.5168 / 64.1 | element 2 |
| 3 | -541.033 | 0.1 | air |  |
| 4 | 60.03 | 4.85 | 1.5168 / 64.1 | element 3 |
| 5 | 260.216 | d5 | air |  |
| 6 | -104.202 | 1.8 | 1.6968 / 55.6 | element 4 |
| 7 | 31.844 | 2.85 | 1.80458 / 25.5 | element 5 |
| 8 | 76.495 | 2.8 | air |  |
| 9 | -31.568 | 2 | 1.6935 / 53.7 | element 6 |
| 10 | -45.264 | d10 | air |  |
| 11 | -515.483 | 1.8 | 1.74077 / 27.6 | element 7 |
| 12 | 122.815 | 4.2 | 1.5168 / 64.1 | element 8 |
| 13 | -34.3 | d13 | air |  |
| 14 | 35.744 | 5 | 1.62374 / 47.1 | element 9 |
| 15 | -32.277 | 1.7 | 1.75692 / 31.6 | element 10 |
| 16 | 430.414 | d16 | air |  |
| 17 | 105.651 | 3.3 | 1.71736 / 29.5 | element 11 |
| 18 | -49.792 | 1.7 | 1.79668 / 45.4 | element 12 |
| 19 | 37.698 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.096 | mm | 0.288 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.3608 | mm | 0.153 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 121.3 | mm | 0.485 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 44.2331 | mm | 0.177 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 204.0004 | mm | 0.816 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.5218 | mm | 0.262 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the diaphragm is between the second and the third lens group, that is in
  front of surface 11. Its distance is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
