# Zoom lens, 14 elements, 100 to 300.004 mm, f/4.5

- lens: US5272564A/embodiment-1
- source: US5272564A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 300.004
- f_number: 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens of internal focusing system". It has 14
elements with spherical surfaces only. The focal length is 100 to 300.004 mm at f/4.5. The table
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

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 4.5 | not given | 2.856 | 39.978 | 21.067 | 65.811621 |
| 2 | 200 | 4.5 | not given | 41.059 | 20.579 | 2.263 | 65.812037 |
| 3 | 300.004 | 4.5 | not given | 53.794 | 1.179 | 8.928 | 65.812539 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.2 | 9 | 1.49782 / 82.6 | element 1 |
| 2 | 2254.65 | 11.777 | air |  |
| 3 | 79.9 | 3 | 1.80384 / 33.9 | element 2 |
| 4 | 51.5 | 14.3 | 1.49782 / 82.6 | element 3 |
| 5 | -10499.426 | 1.276 | air |  |
| 6 | 1900 | 3 | 1.7481 / 52.3 | element 4 |
| 7 | 146 | 3.2 | 1.69895 / 30.1 | element 5 |
| 8 | 238.479 | d8 | air |  |
| 9 | -600 | 2.5 | 1.6516 / 58.5 | element 6 |
| 10 | 46.3 | 9 | air |  |
| 11 | -54.999 | 2.5 | 1.6935 / 53.8 | element 7 |
| 12 | 58.147 | 3.5 | 1.86074 / 23 | element 8 |
| 13 | -6531.374 | d13 | air |  |
| 14 | 130 | 6 | 1.5186 / 70.1 | element 9 |
| 15 | -35.3 | 2.8 | 1.80384 / 33.9 | element 10 |
| 16 | -61.483 | d16 | air |  |
| 17 | 52.85 | 5 | 1.49782 / 82.6 | element 11 |
| 18 | -325.65 | 9 | air |  |
| 19 | -710 | 3 | 1.80518 / 25.4 | element 12 |
| 20 | 286.699 | 40 | air |  |
| 21 | 137 | 4 | 1.54814 / 45.9 | element 13 |
| 22 | -218.675 | 4.3 | air |  |
| 23 | -36.4 | 3 | 1.51835 / 60.3 | element 14 |
| 24 | -82.412 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 65.811 | mm | 0.263 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 65.811 | mm | 0.263 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 300.004 | mm | 1.2 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.811 | mm | 0.263 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the aperture diaphragm is fixed in front of the fourth lens group, which
  begins with surface 17. Its distance is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
