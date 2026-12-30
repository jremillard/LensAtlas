# Zoom lens, 10 elements, 142.8 to 196 mm, f/5.6

- lens: US5666232A/table-5
- source: US5666232A
- example: Table 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 142.8 to 196
- f_number: 5.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co. Ltd. from the patent "Three-group zoom lens". It has 10
elements with spherical surfaces only. The focal length is 142.8 to 196 mm at f/5.6. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 17 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d21 |
|---|---|---|---|---|---|---|
| 1 | 142.8 | 5.6 | not given | 41.82 | 3 | 162.447826 |
| 2 | 167.29 | 5.6 | not given | 19.37 | 11.01 | 162.441213 |
| 3 | 196 | 5.6 | not given | 0.21 | 20.38 | 162.467817 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 323.173 | 6.01 | 1.80501 / 24.75 | element 1 |
| 2 | 3558.927 | 0.02 | air |  |
| 3 | 291.404 | 3 | 1.805 / 47.5 | element 2 |
| 4 | 76.39 | 7.93 | air |  |
| 5 | 250.961 | 1.8 | 1.805 / 47.5 | element 3 |
| 6 | 74.763 | 10.18 | air |  |
| 7 | 79.397 | 10.68 | 1.59485 / 38.52 | element 4 |
| 8 | 413.72 | d8 | air |  |
| 9 | 118.08 | 6.04 | 1.76285 / 38.11 | element 5 |
| 10 | 299.574 | 0.02 | air |  |
| 11 | 48.522 | 9.4 | 1.72296 / 49.58 | element 6 |
| 12 | 94.221 | 9.47 | air |  |
| 13 | 136.25 | 1.8 | 1.80501 / 24.75 | element 7 |
| 14 | 39.134 | 2.57 | air |  |
| 15 | 56.702 | 12 | 1.79138 / 48.86 | element 8 |
| 16 | -1110.558 | d16 | air |  |
| 17 | infinity | 3 | air | stop |
| 18 | -151.91 | 1.8 | 1.80503 / 47.5 | element 9 |
| 19 | 97.083 | 15 | air |  |
| 20 | 392.141 | 7.02 | 1.72188 / 48.74 | element 10 |
| 21 | -96.955 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 142.8 | mm | 0.571 | printed | lens table of Table 5 in text.md |
| f_2 | focal length | position 2 | 167.29 | mm | 0.669 | printed | lens table of Table 5 in text.md |
| f_3 | focal length | position 3 | 196 | mm | 0.784 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 16 is printed as -110.558 and taken as -1110.558 (one
  digit lost). The patent prints -7.78 for this radius divided by the shortest focal length, which
  gives -1111. The printed ratios of the three group focal lengths follow too.
