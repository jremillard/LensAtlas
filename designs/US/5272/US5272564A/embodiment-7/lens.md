# Zoom lens, 15 elements, 100 to 299.699 mm, f/4.5

- lens: US5272564A/embodiment-7
- source: US5272564A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 299.699
- f_number: 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens of internal focusing system". It has 15
elements with spherical surfaces only. The focal length is 100 to 299.699 mm at f/4.5. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 17. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d16 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 4.5 | not given | 1.823 | 40.292 | 20.681 | 53.673553 |
| 2 | 199.697 | 4.5 | not given | 40.278 | 21.02 | 1.498 | 53.676007 |
| 3 | 299.699 | 4.5 | not given | 53.096 | 1.747 | 7.952 | 53.67854 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 9 | 1.49782 / 82.6 | element 1 |
| 2 | 3414.357 | 14.113 | air |  |
| 3 | 81.2 | 3 | 1.80454 / 39.6 | element 2 |
| 4 | 53.4 | 12.3 | 1.49782 / 82.6 | element 3 |
| 5 | 758.5 | 2.464 | air |  |
| 6 | 2200 | 3 | 1.79631 / 40.9 | element 4 |
| 7 | 278.071 | d7 | air |  |
| 8 | -900 | 2.5 | 1.6516 / 58.5 | element 5 |
| 9 | 40 | 3.5 | 1.65844 / 50.8 | element 6 |
| 10 | 43 | 9 | air |  |
| 11 | -50 | 2.5 | 1.717 / 48.1 | element 7 |
| 12 | 62 | 3.5 | 1.86074 / 23 | element 8 |
| 13 | -299.563 | d13 | air |  |
| 14 | 145 | 5.8 | 1.5186 / 70.1 | element 9 |
| 15 | -35.4 | 2.8 | 1.80384 / 33.9 | element 10 |
| 16 | -59.773 | d16 | air |  |
| 17 | 50.7 | 5.53 | 1.48749 / 70.2 | element 11 |
| 18 | 199.634 | 0.2 | air |  |
| 19 | 55 | 3.46 | 1.4645 / 65.8 | element 12 |
| 20 | 342 | 1 | air |  |
| 21 | 142 | 2.2 | 1.80458 / 25.5 | element 13 |
| 22 | 70.068 | 53.4 | air |  |
| 23 | -27.5 | 2.2 | 1.6968 / 55.6 | element 14 |
| 24 | -61.535 | 0.2 | air |  |
| 25 | 120 | 4.5 | 1.58144 / 40.8 | element 15 |
| 26 | -140.845 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 53.675 | mm | 0.215 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 199.697 | mm | 0.799 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.675 | mm | 0.215 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 299.699 | mm | 1.2 | printed | lens table of Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.675 | mm | 0.215 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the aperture diaphragm is fixed in front of the fourth lens group, which
  begins with surface 17. Its distance is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
