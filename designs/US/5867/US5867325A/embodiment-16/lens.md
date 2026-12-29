# Zoom lens, 10 elements, 28.789 to 80.168 mm, f/3.56 to 7

- lens: US5867325A/embodiment-16
- source: US5867325A
- example: Embodiment 16, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.789 to 80.168
- f_number: 3.56 to 7
- half_field_deg: 37.49 to 14.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens ranging to wide angles". It has 10
elements and one aspheric surface. The focal length is 28.789 to 80.168 mm at f/3.56 to 7, with a
half field of 37.49 to 14.84 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 28.7893 | 3.56 | 37.49 | 18.7085 | 8.5816 | 12.553417 |
| 2 | 44.6519 | 4.62 | 25.455 | 9.2052 | 6.1733 | 24.802702 |
| 3 | 80.1676 | 7 | 14.84 | 1.2735 | 4.7419 | 49.056774 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -79.047 | 1.4009 | 1.79668 / 45.37 | element 1 |
| 2 | 16.1826 | 3.1838 | air | asphere |
| 3 | 23.6971 | 3.8206 | 1.79504 / 28.56 | element 2 |
| 4 | 116.6604 | d4 | air |  |
| 5 | 21.6995 | 3.5659 | 1.48749 / 70.45 | element 3 |
| 6 | -66.219 | 0.8915 | air |  |
| 7 | infinity | 1.9103 | air |  |
| 8 | 16.9119 | 2.5471 | 1.5168 / 64.1 | element 4 |
| 9 | 943.2956 | 0.6368 | air |  |
| 10 | -59.0272 | 1.0188 | 1.80454 / 39.61 | element 5 |
| 11 | 10.9709 | 3.6933 | 1.58913 / 61.09 | element 6 |
| 12 | -148.6528 | 0.6368 | air |  |
| 13 | 41.8197 | 2.0377 | 1.7481 / 52.3 | element 7 |
| 14 | -278.5042 | 0.6368 | air |  |
| 15 | infinity | 3.6837 | air | stop |
| 16 | 263.8029 | 1.2735 | 1.79631 / 40.9 | element 8 |
| 17 | 29.6423 | d17 | air |  |
| 18 | 115.5738 | 3.0729 | 1.71736 / 29.5 | element 9 |
| 19 | -35.9756 | 3.5734 | air |  |
| 20 | -13.3328 | 1.2735 | 1.6968 / 55.48 | element 10 |
| 21 | -49.0703 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.3152E-05 | -7.6064E-08 | 2.0703E-10 | -1.9637E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7893 | mm | 0.115 | printed | lens table of Embodiment 16 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.5535 | mm | 0.0502 | printed | lens table of Embodiment 16 in text.md |
| f_2 | focal length | position 2 | 44.6519 | mm | 0.179 | printed | lens table of Embodiment 16 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.8025 | mm | 0.0992 | printed | lens table of Embodiment 16 in text.md |
| f_3 | focal length | position 3 | 80.1676 | mm | 0.321 | printed | lens table of Embodiment 16 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.0555 | mm | 0.196 | printed | lens table of Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
