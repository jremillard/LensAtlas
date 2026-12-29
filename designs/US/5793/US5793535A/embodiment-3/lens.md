# Zoom lens, 11 elements, 39.3 to 165 mm, f/4.5 to 12.5

- lens: US5793535A/embodiment-3
- source: US5793535A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 165
- f_number: 4.5 to 12.5
- half_field_deg: 28.1 to 7.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens having high zoom
ratio". It has 11 elements and 2 aspheric surfaces. The focal length is 39.3 to 165 mm at f/4.5 to
12.5, with a half field of 28.1 to 7.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d19 |
|---|---|---|---|---|---|---|
| 1 | 39.3 | 4.5 | 28.1 | 3.55 | 16.39 | 9.245686 |
| 2 | 103.95 | 9 | 11.5 | 21.02 | 5.63 | 48.420878 |
| 3 | 165 | 12.5 | 7.4 | 26.71 | 2.3 | 82.862011 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30.94 | 1.5 | 1.7432 / 49.3 | element 1 |
| 2 | 50.847 | 4.31 | 1.48749 / 70.2 | element 2 |
| 3 | -23.293 | 0.1 | air |  |
| 4 | 30.306 | 2.89 | 1.48749 / 70.2 | element 3 |
| 5 | -324.945 | d5 | air |  |
| 6 | -15.058 | 1.5 | 1.83481 / 42.7 | element 4 |
| 7 | 14.343 | 2.77 | 1.84666 / 23.8 | element 5 |
| 8 | 93.709 | 0.1 | air |  |
| 9 | 20.854 | 2.6 | 1.84666 / 23.8 | element 6 |
| 10 | 12.629 | 2.58 | 1.60311 / 60.7 | element 7 |
| 11 | -34.566 | 0.1 | air |  |
| 12 | 89.002 | 2.7 | 1.58913 / 61.2 | element 8 |
| 13 | -18.497 | 1 | air | asphere |
| 14 | infinity | d14 | air | stop in the patent, stop |
| 15 | -49.283 | 2.02 | 1.58547 / 29.9 | 14 in the patent, element 9, asphere |
| 16 | -27.261 | 5.03 | air | 15 in the patent |
| 17 | -13.55 | 1.5 | 1.804 / 46.6 | 16 in the patent, element 10 |
| 18 | 52.581 | 2.5 | 1.80518 / 25.4 | 17 in the patent, element 11 |
| 19 | -374.546 | d19 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | 5.0045E-05 | -5.3557E-08 | 1.0787E-09 |
| 15 | 0 | 3.5233E-05 | -2.9181E-08 | 9.7271E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.24 | mm | 0.037 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 103.95 | mm | 0.416 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.32 | mm | 0.193 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 165 | mm | 0.66 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 82.8 | mm | 0.331 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
