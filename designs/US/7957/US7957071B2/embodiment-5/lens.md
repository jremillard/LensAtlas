# Zoom lens, 7 elements, 5 to 19.3 mm, f/2.6 to 5.9

- lens: US7957071B2/embodiment-5
- source: US7957071B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5 to 19.3
- f_number: 2.6 to 5.9
- half_field_deg: 41.3 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Focus adjustment method of zoom lens system". It
has 7 elements and 6 aspheric surfaces. The focal length is 5 to 19.3 mm at f/2.6 to 5.9, with a
half field of 41.3 to 12 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 6, at the distance s6 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | s6 | d6 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 2.6 | 41.3 | 16.51 | 17.11 | 4.08 | 2.49 | 0.594812 |
| 2 | 6.6 | 3 | 33.3 | 11.45 | 12.05 | 5.86 | 2.49 | 0.585843 |
| 3 | 9.8 | 3.7 | 22.8 | 6.71 | 7.31 | 9.91 | 1.98 | 0.582106 |
| 4 | 13.7 | 4.6 | 16.5 | 3.54 | 4.14 | 14.08 | 1.94 | 0.5822 |
| 5 | 19.3 | 5.9 | 12 | 1.45 | 2.05 | 20.07 | 1.4 | 0.590083 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.757 | 0.7 | 1.7725 / 49.6 | element 1 |
| 2 | 7.334 | 3.31 | air |  |
| 3 | 342.56 | 0.8 | 1.54358 / 55.7 | element 2, asphere |
| 4 | 24.928 | 0.1 | air | asphere |
| 5 | 19.159 | 1.4 | 1.92286 / 18.9 | element 3 |
| 6 | 57.522 | d6 | air |  |
| 7 | 6.314 | 2.1 | 1.48749 / 70.2 | element 4, asphere |
| 8 | -15.433 | 0.1 | air | asphere |
| 9 | 5.92 | 1.8 | 1.7725 / 49.6 | element 5 |
| 10 | -13.346 | 0.9 | 1.8061 / 33.3 | element 6 |
| 11 | 3.502 | d11 | air |  |
| 12 | 30.458 | 2 | 1.54358 / 55.7 | element 7, asphere |
| 13 | -12.239 | d13 | air | asphere |
| 14 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.51 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | -1.2328E-03 | 4.9196E-05 | -6.1129E-07 |  |
| 4 | -1 | -1.3424E-03 | 5.1891E-05 | -7.8426E-07 | 1.1619e-09 |
| 7 | -1 | 1.3758E-06 | 1.2745E-05 | -9.7795E-07 |  |
| 8 | -1 | 1.3378E-04 | 1.608E-05 | -1.3847E-06 |  |
| 12 | -1 | -3.1294E-05 | 4.348E-05 | -8.7106E-07 | 2.2679e-08 |
| 13 | -1 | 2.225E-04 | 3.2313E-05 | -1.5637E-07 | 1.1e-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.5 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 6.6 | mm | 0.05 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 9.8 | mm | 0.05 | printed | lens table of Embodiment 5 in text.md |
| f_4 | focal length | position 4 | 13.7 | mm | 0.0548 | printed | lens table of Embodiment 5 in text.md |
| f_5 | focal length | position 5 | 19.3 | mm | 0.0772 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 0.6 mm in front of surface 7. s6 in the table is d6 less 0.6 mm.
