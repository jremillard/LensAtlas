# Zoom lens, 10 elements, 39.3 to 130 mm, f/4.3 to 10.5

- lens: US5572365A/embodiment-1
- source: US5572365A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 130
- f_number: 4.3 to 10.5
- half_field_deg: 28.3 to 9.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 10
elements and 2 aspheric surfaces. The focal length is 39.3 to 130 mm at f/4.3 to 10.5, with a half
field of 28.3 to 9.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d13 | d18 |
|---|---|---|---|---|---|---|
| 1 | 39.3 | 4.3 | 28.3 | 2.76 | 13.87 | 10.004532 |
| 2 | 70 | 6.5 | 16.7 | 9.85 | 6.77 | 30.89243 |
| 3 | 130 | 10.5 | 9.3 | 14.89 | 1.74 | 70.419243 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.95 | 1.4 | 1.84666 / 23.8 | element 1 |
| 2 | -47.044 | 0.1 | air |  |
| 3 | 35.072 | 3.36 | 1.48749 / 70.2 | element 2 |
| 4 | -55.208 | d4 | air |  |
| 5 | -16.903 | 1.4 | 1.7725 / 49.6 | element 3 |
| 6 | 19.405 | 3.89 | 1.80518 / 25.4 | element 4 |
| 7 | 46.412 | 0.2 | air |  |
| 8 | 21.039 | 1.4 | 1.68893 / 31.1 | element 5 |
| 9 | 11.223 | 3.27 | 1.58913 / 61.2 | element 6 |
| 10 | -65.898 | 0.2 | air |  |
| 11 | 47.239 | 2.93 | 1.58313 / 59.4 | element 7 |
| 12 | -18.615 | 1.36 | air | asphere |
| 13 | infinity | d13 | air | stop in the patent, stop |
| 14 | -66.286 | 2.94 | 1.58547 / 29.9 | 13 in the patent, element 8, asphere |
| 15 | -23.483 | 2.96 | air | 14 in the patent |
| 16 | -11.978 | 1.5 | 1.7725 / 49.6 | 15 in the patent, element 9 |
| 17 | 140.775 | 2 | 1.80518 / 25.4 | 16 in the patent, element 10 |
| 18 | -1193.816 | d18 | air | 17 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 5.2891E-05 | 1.2176E-07 | -2.3721E-09 | 0 |
| 14 | 0 | 5.7945E-05 | 3.1647E-08 | 1.9401E-09 | 2.8943E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.81 | mm | 0.123 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 130 | mm | 0.52 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.3 | mm | 0.281 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
