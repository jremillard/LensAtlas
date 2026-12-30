# Zoom lens, 9 elements, 8 to 38 mm, f/2.8 to 4.5

- lens: US6853496B2/embodiment-5
- source: US6853496B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 8 to 38
- f_number: 2.8 to 4.5
- half_field_deg: 31.7 to 6.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 9 elements and 3
aspheric surfaces. The focal length is 8 to 38 mm at f/2.8 to 4.5, with a half field of 31.7 to 6.8
degrees. The table gives 4 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | s9 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8 | 2.8 | 31.7 | 0.8 | 20.29 | 19.32 | 9.32 | 1.63 |
| 2 | 12 | 3.2 | 20.9 | 6.11 | 14.98 | 14.01 | 12.04 | 1.31 |
| 3 | 18 | 3.6 | 14.1 | 10.78 | 10.31 | 9.34 | 14.87 | 1.4 |
| 4 | 38 | 4.5 | 6.8 | 18.22 | 2.87 | 1.9 | 20.73 | 2.91 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.447 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 23.573 | 3.15 | 1.72916 / 54.7 | element 2 |
| 3 | -1427.111 | d3 | air |  |
| 4 | 34.168 | 0.8 | 1.883 / 40.8 | element 3 |
| 5 | 8.472 | 3.26 | air |  |
| 6 | -22.545 | 0.8 | 1.72916 / 54.7 | element 4 |
| 7 | 22.545 | 0.39 | air |  |
| 8 | 12.988 | 2.3 | 1.82114 | element 5, asphere |
| 9 | 93.473 | d9 | air |  |
| 10 | 10.08 | 2.81 | 1.58636 / 60.9 | element 6, asphere |
| 11 | -22.888 | 0.1 | air | asphere |
| 12 | 6.11 | 2.01 | 1.497 / 81.6 | element 7 |
| 13 | 10.452 | 1.15 | 1.84666 / 23.8 | element 8 |
| 14 | 4.661 | d14 | air |  |
| 15 | 14.238 | 2.2 | 1.6968 / 55.5 | element 9 |
| 16 | 50.018 | d16 | air |  |
| 17 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -7.5433E-05 | -6.2067E-07 | 5.1962E-10 |
| 10 | 0 | -1.1966E-04 | 3.3551E-07 | -2.0473E-10 |
| 11 | 0 | 1.0574E-04 | 4.9431E-08 | 3.3E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | lens table of Embodiment 5 in text.md |
| f_4 | focal length | position 4 | 38 | mm | 0.152 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent says that the stop is 0.97 mm in front of surface 10. s9 is the space d9 less these
  0.97 mm.
- The Abbe number of element 5 is printed as 0.0. Only its index is given here.
