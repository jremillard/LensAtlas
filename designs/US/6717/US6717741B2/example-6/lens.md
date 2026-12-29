# Zoom lens, 6 elements, 39.77 to 131.501 mm, f/5.1 to 15.25

- lens: US6717741B2/example-6
- source: US6717741B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.77 to 131.501
- f_number: 5.1 to 15.25
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 6 elements and 7 aspheric
surfaces. The focal length is 39.77 to 131.501 mm at f/5.1 to 15.25. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 |
|---|---|---|---|---|---|
| 1 | 39.77 | 5.1 | not given | 11.6508 | 8.003654 |
| 2 | 75.17 | 8.719 | not given | 4.4266 | 35.672976 |
| 3 | 131.501 | 15.252 | not given | 0.95 | 79.700433 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.6904 | 0.6 | 1.788 / 47.37 | element 1, asphere |
| 2 | -57.7042 | 0.2 | air | asphere |
| 3 | 11.2967 | 2.7 | 1.497 / 81.54 | element 2 |
| 4 | -20.074 | 3.9132 | air |  |
| 5 | infinity | 0.6 | air | stop |
| 6 | -96.7994 | 0.5347 | 1.48749 / 70.23 | element 3 |
| 7 | -43.8506 | d7 | air | asphere |
| 8 | -23.1667 | 0.8 | 1.7859 / 44.2 | element 4, asphere |
| 9 | -35.7022 | 0.5434 | air |  |
| 10 | -391.7831 | 4.1279 | 1.84666 / 23.78 | element 5, asphere |
| 11 | -36.0565 | 3.8482 | air | asphere |
| 12 | -9.6199 | 1.2 | 1.755 / 52.32 | element 6, asphere |
| 13 | -35.3597 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.9609E-05 | 3.3251E-06 | -1.4891E-07 | 2.6099E-09 |
| 2 | 0 | 2.2433E-05 | 3.7225E-06 | -1.412E-07 | 2.5915E-09 |
| 7 | 0 | 2.9241E-04 | -1.7508E-06 | 2.753E-07 | -3.753E-09 |
| 8 | 0 | 5.4319E-04 | -9.5221E-06 | 7.7241E-08 | 6.2262E-11 |
| 10 | -29920 | -6.509E-04 | 9.3598E-06 | 5.8021E-10 | -8.0907E-10 |
| 11 | 0 | -2.0147E-04 | 3.3764E-07 | 5.1496E-08 | -4.8229E-10 |
| 12 | 0 | -3.9514E-06 | -3.2189E-07 | 3.4497E-08 | -1.1515E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.77 | mm | 0.159 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.004 | mm | 0.032 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 75.17 | mm | 0.301 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.674 | mm | 0.143 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 131.501 | mm | 0.526 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 79.705 | mm | 0.319 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
