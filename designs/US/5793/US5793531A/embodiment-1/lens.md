# Zoom lens, 16 elements, 51.398 to 97.001 mm, f/4

- lens: US5793531A/embodiment-1
- source: US5793531A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.398 to 97.001
- f_number: 4
- half_field_deg: 23.15 to 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 16 elements with spherical
surfaces only. The focal length is 51.398 to 97.001 mm at f/4, with a half field of 23.15 to 12.4
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d20 | d24 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 51.3979 | 4 | 23.15 | 23.44 | 8.9961 | 18.4119 | 38.050888 |
| 2 | 69.9986 | 4 | not given | 9.9471 | 11.2133 | 14.7629 | 52.977746 |
| 3 | 97.0009 | 4 | 12.4 | 1.5969 | 14.5035 | 2.3738 | 70.430456 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.1201 | 2.4 | 1.56384 / 60.82 | element 1 |
| 2 | 44.1926 | 6.2015 | air |  |
| 3 | 132.45366 | 6.4078 | 1.80384 / 33.9 | element 2 |
| 4 | -177.3884 | 6.509 | air |  |
| 5 | 370.0285 | 2 | 1.79668 / 45.42 | element 3 |
| 6 | 41.0081 | 14.1705 | air |  |
| 7 | -37.4824 | 1.8 | 1.48749 / 70.24 | element 4 |
| 8 | -387.017 | 0.1 | air |  |
| 9 | 90.2587 | 2.9464 | 1.86074 / 23 | element 5 |
| 10 | 248.8498 | d10 | air |  |
| 11 | 306.452 | 3.9535 | 1.48749 / 70.24 | element 6 |
| 12 | -84.3103 | 0.1 | air |  |
| 13 | 58.2272 | 2 | 1.80458 / 25.49 | element 7 |
| 14 | 39.6512 | 6.3123 | 1.48749 / 70.24 | element 8 |
| 15 | -154.0806 | 0.1 | air |  |
| 16 | 46.8104 | 10.457 | 1.48749 / 70.24 | element 9 |
| 17 | -51.1195 | 1.8 | 1.80458 / 25.49 | element 10 |
| 18 | 238.8114 | 0.1 | air |  |
| 19 | 82.5743 | 2.4888 | 1.58144 / 40.77 | element 11 |
| 20 | 163.6888 | d20 | air |  |
| 21 | infinity | 2 | air | stop |
| 22 | -533.2237 | 3.8739 | 1.86074 / 23 | element 12 |
| 23 | -40.3229 | 2.9772 | 1.58913 / 61.18 | element 13 |
| 24 | 32.1246 | d24 | air |  |
| 25 | 46.8185 | 5.9217 | 1.60311 / 60.67 | element 14 |
| 26 | -55.1505 | 2.323 | air |  |
| 27 | 75.8824 | 2.7158 | 1.60717 / 40.37 | element 15 |
| 28 | 228.0132 | 4.5934 | air |  |
| 29 | -41.4005 | 1.8 | 1.80458 / 25.49 | element 16 |
| 30 | -812.6967 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.3979 | mm | 0.206 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 69.9986 | mm | 0.28 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 97.0009 | mm | 0.388 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
