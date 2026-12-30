# Zoom lens, 12 elements, 71.484 to 204.986 mm, f/4.08 to 5.48

- lens: US5715088A/embodiment-3
- source: US5715088A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: constant index
- configurations: 2
- object: infinity
- focal_length_mm: 71.484 to 204.986
- f_number: 4.08 to 5.48
- half_field_deg: 17.34 to 5.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system with function of reducing image
vibration". It has 12 elements with spherical surfaces only. The focal length is 71.484 to 204.986
mm at f/4.08 to 5.48, with a half field of 17.34 to 5.89 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.5876 um.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d21 |
|---|---|---|---|---|---|---|
| 1 | 71.484 | 4.08 | 17.34 | 1.741 | 16.955 | 40.894517 |
| 2 | 204.986 | 5.48 | 5.89 | 36.548 | 1.035 | 68.721377 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.745 | 3.7 | 1.5168 | element 1 |
| 2 | 4325.365 | 0.1 | air |  |
| 3 | 87.61 | 2 | 1.80458 | element 2 |
| 4 | 52.453 | 7.7 | 1.5168 | element 3 |
| 5 | -416.541 | d5 | air |  |
| 6 | -150.751 | 1.2 | 1.6516 | element 4 |
| 7 | 20.543 | 3.4 | 1.86074 | element 5 |
| 8 | 36.374 | 4.2 | air |  |
| 9 | -35.484 | 1.2 | 1.6516 | element 6 |
| 10 | 2544.21 | d10 | air |  |
| 11 | 102.637 | 4.5 | 1.50137 | element 7 |
| 12 | -38.242 | 0.2 | air |  |
| 13 | 64.391 | 5.3 | 1.5186 | element 8 |
| 14 | -31.604 | 1.4 | 1.7552 | element 9 |
| 15 | -370.566 | 0.8 | air |  |
| 16 | 29.236 | 3.6 | 1.713 | element 10 |
| 17 | 44.126 | 40.2 | air |  |
| 18 | -18.138 | 2.1 | 1.76684 | element 11 |
| 19 | -28.876 | 0.2 | air |  |
| 20 | -4032.011 | 2.8 | 1.72825 | element 12 |
| 21 | -71.443 | d21 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.484 | mm | 0.286 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.899 | mm | 0.164 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 204.986 | mm | 0.82 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 68.732 | mm | 0.275 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it stands in the third group, between the lens with the surfaces 16 and
  17 and the lens with the surfaces 18 and 19. Its place in this space of 40.2 mm is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
