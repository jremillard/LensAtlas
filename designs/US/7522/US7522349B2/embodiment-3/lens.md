# Zoom lens, 9 elements, 4.4 to 20.9 mm, f/2.8 to 5.1

- lens: US7522349B2/embodiment-3
- source: US7522349B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 20.9
- f_number: 2.8 to 5.1
- half_field_deg: 40.2 to 9.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Wide-angle zoom lens system". It has 9 elements and
4 aspheric surfaces. The focal length is 4.4 to 20.9 mm at f/2.8 to 5.1, with a half field of 40.2
to 9.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 9, at the distance s9 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | s9 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 2.8 | 40.2 | 0.8 | 14.42 | 13.67 | 4.03 | 1.71 | 0.798547 |
| 2 | 12 | 4.2 | 15.7 | 8.96 | 6.24 | 5.49 | 11.54 | 1.18 | 0.785103 |
| 3 | 20.9 | 5.1 | 9.2 | 12.91 | 2.35 | 1.6 | 17.04 | 2.16 | 0.780176 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.166 | 0.7 | 1.84666 / 23.8 | element 1 |
| 2 | 17.953 | 2.74 | 1.72916 / 54.7 | element 2 |
| 3 | 127.295 | d3 | air |  |
| 4 | 55.075 | 1 | 1.883 / 40.8 | element 3 |
| 5 | 5.634 | 2.84 | air |  |
| 6 | -13.346 | 1 | 1.8044 / 39.6 | element 4, asphere |
| 7 | 20.773 | 0.32 | air |  |
| 8 | 15.403 | 2.09 | 1.84666 / 23.8 | element 5 |
| 9 | -23.963 | d9 | air |  |
| 10 | 6.266 | 2.61 | 1.58636 / 60.9 | element 6, asphere |
| 11 | -15.851 | 0.1 | air | asphere |
| 12 | 6.68 | 1.41 | 1.6968 / 55.5 | element 7 |
| 13 | 12.94 | 0.8 | 1.84666 / 23.8 | element 8 |
| 14 | 3.753 | d14 | air |  |
| 15 | 24 | 2.34 | 1.58636 / 60.9 | element 9, asphere |
| 16 | -11.228 | d16 | air |  |
| 17 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 1.5309E-04 | -1.1054E-06 | 9.4152E-08 |
| 10 | 0 | -6.3315E-04 | -6.8366E-06 | -1.6779E-06 |
| 11 | 0 | 1.2851E-04 | 7.3528E-07 | -2.1394E-06 |
| 15 | 0 | -2.691E-04 | -1.5003E-06 | 3.3645E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.8 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 20.9 | mm | 0.0836 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent puts it 0.75 in front of surface 10.
