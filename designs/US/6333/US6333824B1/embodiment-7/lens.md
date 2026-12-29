# Zoom lens, 7 elements, 29 to 78.68 mm, f/4.6 to 12.5

- lens: US6333824B1/embodiment-7
- source: US6333824B1
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 78.68
- f_number: 4.6 to 12.5
- half_field_deg: 30.76 to 12.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system consisting of two lens
units". It has 7 elements and 2 aspheric surfaces. The focal length is 29 to 78.68 mm at f/4.6 to
12.5, with a half field of 30.76 to 12.39 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 |
|---|---|---|---|---|---|
| 1 | 29 | 4.6 | 30.76 | 8.6357 | 9.116651 |
| 2 | 47.42 | 7.6 | 20.01 | 4 | 26.881694 |
| 3 | 78.68 | 12.5 | 12.39 | 1.1 | 57.028818 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 263.919 | 1.35 | 1.79952 / 42.22 | element 1 |
| 2 | 30.5668 | 0.15 | 1.5254 / 51.81 | element 2 |
| 3 | 43.0132 | 2.5161 | air | asphere |
| 4 | 72.402 | 1.2 | 1.72342 / 37.95 | element 3 |
| 5 | 12.479 | 5.6274 | 1.60311 / 60.64 | element 4 |
| 6 | -9.4997 | 0.8 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -33.35 | 0.25 | 1.5254 / 51.81 | element 5, asphere |
| 9 | -44.5032 | 1.8 | 1.61293 / 36.99 | element 6 |
| 10 | -20.6465 | 3.8446 | air |  |
| 11 | -7.9658 | 1.3 | 1.741 / 52.64 | element 7 |
| 12 | -32.9097 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 38.885 | 3.2185E-04 | 1.0117E-05 | -4.2093E-07 | 1.9157E-08 |
| 8 | -97.091 | -1.5964E-04 | 1.1607E-05 | -2.1807E-07 | 2.289E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.11641 | mm | 0.0365 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 47.42 | mm | 0.19 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.8808 | mm | 0.108 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 78.68 | mm | 0.315 | printed | lens table of Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57.02632 | mm | 0.228 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
