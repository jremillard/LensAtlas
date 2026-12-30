# Zoom lens, 7 elements, 5.1 to 19.7 mm, f/2.6 to 5.9

- lens: US7830614B2/embodiment-6
- source: US7830614B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 19.7
- f_number: 2.6 to 5.9
- half_field_deg: 40.5 to 11.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system and electronic imaging apparatus
that uses the same". It has 7 elements and 6 aspheric surfaces. The focal length is 5.1 to 19.7 mm
at f/2.6 to 5.9, with a half field of 40.5 to 11.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | s6 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.6 | 40.5 | 17.37 | 16.77 | 3.79 | 2.55 | 0.5926 |
| 2 | 9.11 | 3.6 | 24.7 | 8.57 | 7.97 | 8.64 | 1.99 | 0.586672 |
| 3 | 19.7 | 5.9 | 11.8 | 2.15 | 1.55 | 19.52 | 1.4 | 0.560542 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.577 | 0.7 | 1.7725 / 49.6 | element 1 |
| 2 | 6.955 | 3.05 | air |  |
| 3 | 92.459 | 0.8 | 1.54358 / 55.7 | element 2, asphere |
| 4 | 25.183 | 0.1 | air | asphere |
| 5 | 16.569 | 1.4 | 1.92286 / 18.9 | element 3 |
| 6 | 35.468 | d6 | air |  |
| 7 | 6.225 | 2.17 | 1.525 / 70.6 | element 4, asphere |
| 8 | -15.76 | 0.1 | air | asphere |
| 9 | 6.469 | 1.7 | 1.7725 / 49.6 | element 5 |
| 10 | -14.444 | 1 | 1.8061 / 33.3 | element 6 |
| 11 | 3.558 | d11 | air |  |
| 12 | 28.764 | 2 | 1.54358 / 55.7 | element 7, asphere |
| 13 | -13.721 | d13 | air | asphere |
| 14 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.51 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | -1.2271E-03 | 4.9395E-05 | -6.2497E-07 | 0 |
| 4 | -1 | -1.3508E-03 | 5.1684E-05 | -7.9935E-07 | 4.0661E-10 |
| 7 | -1 | -1.0773E-05 | 8.5317E-06 | -1.0729E-06 | 0 |
| 8 | -1 | 1.4803E-04 | 1.2663E-05 | -1.6805E-06 | 0 |
| 12 | -1 | -1.9371E-05 | 4.367E-05 | -1.864E-06 | 3.7838E-08 |
| 13 | -1 | 1.2726E-04 | 3.0702E-05 | -1.0506E-06 | 1.8519E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 9.11 | mm | 0.0364 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 19.7 | mm | 0.0788 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent puts it 0.6 mm in front of surface 7, so s6 is d6 less 0.6.
