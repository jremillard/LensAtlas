# Zoom lens, 11 elements, 6.39758 to 62.70091 mm, f/2.805 to 3.5783

- lens: US6829101B2/example-10
- source: US6829101B2
- example: Example 10, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.39758 to 62.70091
- f_number: 2.805 to 3.5783
- half_field_deg: 30.3 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and image pickup apparatus". It has
11 elements and 3 aspheric surfaces. The focal length is 6.39758 to 62.70091 mm at f/2.805 to
3.5783, with a half field of 30.3 to 3.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.39758 | 2.805 | 30.3 | 1 | 23.39641 | 5.08854 | 3.97879 | 4.89041 |
| 2 | 19.90305 | 3.4652 | 10.3 | 13.04725 | 11.34911 | 0.98395 | 5.27789 | 7.6959 |
| 3 | 62.70091 | 3.5783 | 3.3 | 22.19659 | 2.2 | 0.8 | 10.91343 | 2.24422 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.7372 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 30.7447 | 0.16 | air |  |
| 3 | 31.6872 | 6.15 | 1.497 / 81.54 | element 2 |
| 4 | -376.2259 | 0.15 | air |  |
| 5 | 25.957 | 4.25 | 1.618 / 63.33 | element 3 |
| 6 | 97.5281 | d6 | air |  |
| 7 | 110.7491 | 1.1 | 1.883 / 40.76 | element 4 |
| 8 | 8.507 | 4.2 | air |  |
| 9 | -22.1162 | 0.85 | 1.51823 / 58.9 | element 5 |
| 10 | 10.7795 | 3.55 | 1.84666 / 23.78 | element 6 |
| 11 | 63.0843 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.8179 | 3.5 | 1.618 / 63.33 | element 7, asphere |
| 14 | -9.9739 | 0.8 | 1.6968 / 55.53 | element 8 |
| 15 | -29.5518 | 0.2 | air |  |
| 16 | 11.9593 | 2.2 | 1.48749 / 70.23 | element 9 |
| 17 | 77.5578 | 0.8 | 1.71736 / 29.52 | element 10 |
| 18 | 5.0858 | d18 | air |  |
| 19 | 11.3314 | 2.9 | 1.58913 / 61.15 | element 11, asphere |
| 20 | -50.6448 | d20 | air | asphere |
| 21 | infinity | 1.2 | 1.51633 / 64.14 |  |
| 22 | infinity | 1.1 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.8 | air |  |
| 24 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 25 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.9798 | 3.7702E-05 | -2.0914E-07 | 9.9962E-09 | 0 |
| 19 | 0.4553 | -1.7395E-04 | -6.7665E-06 | 5.9083E-07 | -1.6446E-08 |
| 20 | 29.7506 | -1.6427E-04 | -9.5281E-06 | 7.7745E-07 | -1.9113E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.39758 | mm | 0.0256 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 19.90305 | mm | 0.0796 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 62.70091 | mm | 0.251 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
