# Zoom lens, 10 elements, 39.3 to 155.02 mm, f/4.5 to 12.5

- lens: US5793535A/embodiment-5
- source: US5793535A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 155.02
- f_number: 4.5 to 12.5
- half_field_deg: 28.2 to 7.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens having high zoom
ratio". It has 10 elements and 2 aspheric surfaces. The focal length is 39.3 to 155.02 mm at f/4.5
to 12.5, with a half field of 28.2 to 7.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 39.3 | 4.5 | 28.2 | 3.12 | 17.65 | 11.055824 |
| 2 | 104 | 9.3 | 11.5 | 17.01 | 5.39 | 55.775161 |
| 3 | 155.02 | 12.5 | 7.8 | 20.19 | 2.3 | 90.358155 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.252 | 2 | 1.762 / 40.1 | element 1 |
| 2 | 199.328 | 3.68 | 1.51742 / 52.4 | element 2 |
| 3 | -22.457 | 0.1 | air |  |
| 4 | 34.401 | 3.69 | 1.48749 / 70.2 | element 3 |
| 5 | -88.478 | d5 | air |  |
| 6 | -16.15 | 1.5 | 1.83481 / 42.7 | element 4 |
| 7 | 20.459 | 3.75 | 1.84666 / 23.8 | element 5 |
| 8 | 131.509 | 0.1 | air |  |
| 9 | 22.182 | 2.6 | 1.84666 / 23.8 | element 6 |
| 10 | 14.056 | 2.58 | 1.56883 / 56.3 | element 7 |
| 11 | -42.251 | 0.1 | air |  |
| 12 | 99.714 | 2.62 | 1.58913 / 61.2 | element 8 |
| 13 | -18.566 | 1 | air | asphere |
| 14 | infinity | d14 | air | stop in the patent, stop |
| 15 | -42.021 | 2.32 | 1.58547 / 29.9 | 14 in the patent, element 9, asphere |
| 16 | -21.663 | 3.1 | air | 15 in the patent |
| 17 | -13 | 2 | 1.618 / 63.4 | 16 in the patent, element 10 |
| 18 | 81.676 | d18 | air | 17 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | 4.513E-05 | -7.7045E-08 | 1.4613E-09 |
| 15 | 0 | 3.912E-05 | -4.2549E-08 | 1.3687E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.06 | mm | 0.0442 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 104 | mm | 0.416 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.81 | mm | 0.223 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 155.02 | mm | 0.62 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 90.45 | mm | 0.362 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
