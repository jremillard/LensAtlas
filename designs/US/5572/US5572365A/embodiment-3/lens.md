# Zoom lens, 10 elements, 39.3 to 130 mm, f/4 to 8.5

- lens: US5572365A/embodiment-3
- source: US5572365A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 130
- f_number: 4 to 8.5
- half_field_deg: 28.4 to 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 10
elements and 2 aspheric surfaces. The focal length is 39.3 to 130 mm at f/4 to 8.5, with a half
field of 28.4 to 9.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 39.3 | 4 | 28.4 | 2.69 | 14.66 | 0.7 | 9.037476 |
| 2 | 70 | 5.8 | 16.7 | 10.23 | 7.11 | 6.02 | 24.705809 |
| 3 | 130 | 8.5 | 9.4 | 15.46 | 1.89 | 24.92 | 47.608094 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.619 | 1.4 | 1.84666 / 23.8 | element 1 |
| 2 | -44.207 | 0.1 | air |  |
| 3 | 40.948 | 3.36 | 1.48749 / 70.2 | element 2 |
| 4 | -63.617 | d4 | air |  |
| 5 | -16.878 | 1.4 | 1.7725 / 49.6 | element 3 |
| 6 | 21.666 | 2.23 | 1.80518 / 25.4 | element 4 |
| 7 | 45.29 | 0.2 | air |  |
| 8 | 20.528 | 1.4 | 1.68893 / 31.1 | element 5 |
| 9 | 11.947 | 4.45 | 1.58913 / 61.2 | element 6 |
| 10 | -73.237 | 0.2 | air |  |
| 11 | 50.577 | 3.41 | 1.5924 / 68.3 | element 7 |
| 12 | -18.709 | 0.9 | air | asphere |
| 13 | infinity | d13 | air | stop in the patent, stop |
| 14 | -158.193 | 3.02 | 1.58547 / 29.9 | 13 in the patent, element 8, asphere |
| 15 | -28.623 | 3.37 | air | 14 in the patent |
| 16 | -12.699 | 1.5 | 1.7725 / 49.6 | 15 in the patent, element 9 |
| 17 | 177.098 | d17 | air | 16 in the patent |
| 18 | 50.479 | 2 | 1.80518 / 25.4 | 17 in the patent, element 10 |
| 19 | 59.769 | d19 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 5.3919E-05 | 5.3053E-08 | -2.2544E-10 | 0 |
| 14 | 0 | 5.018E-05 | 1.0199E-08 | 1.6505E-10 | -1.8065E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.03 | mm | 0.0361 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.65 | mm | 0.0986 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 130 | mm | 0.52 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 47.56 | mm | 0.19 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
