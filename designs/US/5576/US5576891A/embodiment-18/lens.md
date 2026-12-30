# Zoom lens, 7 elements, 39.106 to 101.626 mm, f/4.6 to 9.2

- lens: US5576891A/embodiment-18
- source: US5576891A
- example: Embodiment 18, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.106 to 101.626
- f_number: 4.6 to 9.2
- half_field_deg: 28.3 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
2 aspheric surfaces. The focal length is 39.106 to 101.626 mm at f/4.6 to 9.2, with a half field of
28.3 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 39.106 | 4.6 | 28.3 | 16.54 | 6.981390 |
| 2 | 63.063 | not given | not given | 7.87 | 31.732922 |
| 3 | 101.626 | 9.2 | 12 | 2.5 | 71.573246 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.906 | 1.89 | 1.56732 / 42.84 | element 1 |
| 2 | 35.108 | 2.03 | air |  |
| 3 | -16.417 | 1.5 | 1.835 / 42.98 | element 2 |
| 4 | 16.259 | 0.12 | air |  |
| 5 | 16.783 | 4.15 | 1.58913 / 61.25 | element 3 |
| 6 | -18.991 | 0.1 | air | asphere |
| 7 | 66.604 | 4.72 | 1.58313 / 59.46 | element 4 |
| 8 | -17.731 | 0.5 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -61.845 | 2.99 | 1.70154 / 41.15 | element 5 |
| 11 | -20.864 | 2.83 | air | asphere |
| 12 | -15.682 | 1.5 | 1.7433 / 49.22 | element 6 |
| 13 | -929.844 | 3.28 | air |  |
| 14 | -21.191 | 1.8 | 1.5168 / 64.2 | element 7 |
| 15 | -40.39 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.31061 | 1.00985E-05 | -2.65368E-07 | 7.22642E-09 | -6.36863E-11 |
| 11 | 0.29985 | -6.08525E-06 | 8.98227E-08 | -1.0719E-09 | 2.45612E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.106 | mm | 0.156 | printed | lens table of Embodiment 18 in text.md |
| f_2 | focal length | position 2 | 63.063 | mm | 0.252 | printed | lens table of Embodiment 18 in text.md |
| f_3 | focal length | position 3 | 101.626 | mm | 0.407 | printed | lens table of Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric term A6 of surface 6 is printed as -2.65368E-8. The picture is sharp at all three
  positions only with -2.65368E-7, fifteen times better than as printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
