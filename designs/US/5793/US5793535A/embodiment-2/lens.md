# Zoom lens, 11 elements, 39.3 to 160.05 mm, f/4.5 to 12.5

- lens: US5793535A/embodiment-2
- source: US5793535A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 160.05
- f_number: 4.5 to 12.5
- half_field_deg: 28.1 to 7.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens having high zoom
ratio". It has 11 elements and 2 aspheric surfaces. The focal length is 39.3 to 160.05 mm at f/4.5
to 12.5, with a half field of 28.1 to 7.6 degrees. The table gives 3 positions.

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
| 1 | 39.3 | 4.5 | 28.1 | 3.55 | 16.38 | 9.352166 |
| 2 | 104.01 | 9.3 | 11.5 | 20.85 | 5.51 | 49.996107 |
| 3 | 160.05 | 12.5 | 7.6 | 27.02 | 2.3 | 81.934747 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.543 | 1.5 | 1.7432 / 49.3 | element 1 |
| 2 | 51.477 | 4.39 | 1.48749 / 70.2 | element 2 |
| 3 | -23.584 | 0.1 | air |  |
| 4 | 32.049 | 2.81 | 1.48749 / 70.2 | element 3 |
| 5 | -307.465 | d5 | air |  |
| 6 | -15.12 | 1.5 | 1.83481 / 42.7 | element 4 |
| 7 | 14.859 | 2.74 | 1.84666 / 23.8 | element 5 |
| 8 | 106.935 | 0.1 | air |  |
| 9 | 21.309 | 2.6 | 1.84666 / 23.8 | element 6 |
| 10 | 12.807 | 2.58 | 1.60311 / 60.7 | element 7 |
| 11 | -37.38 | 0.1 | air |  |
| 12 | 81.734 | 2.71 | 1.58913 / 61.2 | element 8 |
| 13 | -18.383 | 1 | air | asphere |
| 14 | infinity | d14 | air | stop in the patent, stop |
| 15 | -46.612 | 2.03 | 1.58547 / 29.9 | 14 in the patent, element 9, asphere |
| 16 | -26.197 | 5.33 | air | 15 in the patent |
| 17 | -13.55 | 1.5 | 1.804 / 46.6 | 16 in the patent, element 10 |
| 18 | 60.033 | 2.42 | 1.80518 / 25.4 | 17 in the patent, element 11 |
| 19 | -275.447 | d19 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | 4.9305E-05 | -4.0046E-08 | 1.0096E-09 |
| 15 | 0 | 3.2289E-05 | -4.9356E-08 | 1.4358E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.35 | mm | 0.0374 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 104.01 | mm | 0.416 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.02 | mm | 0.2 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 160.05 | mm | 0.64 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 81.97 | mm | 0.328 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
