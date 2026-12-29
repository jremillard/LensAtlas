# Zoom lens, 7 elements, 29.02 to 53.91 mm, f/4.63 to 7.78

- lens: US5864435A/example-3
- source: US5864435A
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29.02 to 53.91
- f_number: 4.63 to 7.78
- half_field_deg: 36.6 to 22.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co. Ltd. from the patent "Compact wide-angle zoom lens". It has 7
elements and 4 aspheric surfaces. The focal length is 29.02 to 53.91 mm at f/4.63 to 7.78, with a
half field of 36.6 to 22.1 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 29.02 | 4.63 | 36.6 | 8.1 | 9.731628 |
| 2 | 53.91 | 7.78 | 22.1 | 2.94 | 34.20918 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.331 | 1.42 | 1.805 / 28.85 | element 1, asphere |
| 2 | 500.007 | 0.68 | air | asphere |
| 3 | -30.515 | 1.1 | 1.485 / 62.11 | element 2 |
| 4 | 20.313 | 2.46 | 1.55616 / 57.95 | element 3 |
| 5 | -29.264 | 1.15 | air |  |
| 6 | 50 | 3.07 | 1.48749 / 70.4 | element 4 |
| 7 | -9.23 | 0.8 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -54.583 | 1.8 | 1.4902 / 57.49 | element 5, asphere |
| 10 | -67.319 | 0.4 | air | asphere |
| 11 | -58.164 | 1.85 | 1.71564 / 29.22 | element 6 |
| 12 | -34.898 | 3.45 | air |  |
| 13 | -8.031 | 1.1 | 1.805 / 44.88 | element 7 |
| 14 | -22.526 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.72537553 | 1.7611837E-04 | 1.6135279E-06 | -3.9297525E-08 | -1.4670743E-09 |
| 2 | 0.0010682 | 4.7943595E-04 | 5.5145925E-06 | 8.5799181E-08 | -1.4859383E-09 |
| 9 | -0.10714855 | 1.988496E-04 | 3.3184114E-06 | -1.6104725E-08 | 2.5033932E-10 |
| 10 | -0.00116715 | 7.1462984E-05 | 9.6859141E-07 | 1.7435756E-08 | -5.5237571E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.02 | mm | 0.116 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 53.91 | mm | 0.216 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints the angles the other way round, the smaller one for the short focal
  length. That is a misprint, and they are exchanged here.
