# Zoom lens, 13 elements, 9.17 to 17.72 mm, f/4.07 to 5.71

- lens: US7738184B2/example-3
- source: US7738184B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.17 to 17.72
- f_number: 4.07 to 5.71
- half_field_deg: 51.4 to 32.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus incorporating
the same". It has 13 elements and 6 aspheric surfaces. The focal length is 9.17 to 17.72 mm at
f/4.07 to 5.71, with a half field of 51.4 to 32.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d23 |
|---|---|---|---|---|---|
| 1 | 9.17 | 4.07 | 51.4 | 21.99 | 33.609039 |
| 2 | 12.75 | 4.82 | 41.6 | 10.51 | 41.169738 |
| 3 | 17.72 | 5.71 | 32.35 | 2.26 | 51.676047 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 266.41 | 3.2 | 1.5831 / 59.4 | element 1, asphere |
| 2 | 11.68 | 11.2 | air | asphere |
| 3 | 110.34 | 3 | 1.5254 / 55.8 | element 2, asphere |
| 4 | 100.84 | 4.55 | air | asphere |
| 5 | 317.85 | 1.2 | 1.6031 / 60.6 | element 3 |
| 6 | 19.56 | 2.9 | air |  |
| 7 | -47.75 | 1.1 | 1.6031 / 60.6 | element 4 |
| 8 | 37.85 | 0.2 | air |  |
| 9 | 21.88 | 4.5 | 1.6398 / 34.5 | element 5 |
| 10 | -68.08 | d10 | air |  |
| 11 | infinity | 1.2 | air | stop |
| 12 | 17.27 | 3.3 | 1.575 / 41.5 | element 6 |
| 13 | -18.41 | 2 | 1.4875 / 70.2 | element 7 |
| 14 | 428.68 | 0.8 | air |  |
| 15 | 24.83 | 3.7 | 1.5163 / 64.1 | element 8 |
| 16 | -14.63 | 1.2 | 1.883 / 40.8 | element 9 |
| 17 | 11.31 | 3.4 | 1.4875 / 70.2 | element 10 |
| 18 | -158.96 | 0.2 | air |  |
| 19 | 34.27 | 4.3 | 1.4964 / 81.5 | element 11, asphere |
| 20 | -16.14 | 0.4 | air | asphere |
| 21 | -21.07 | 1 | 1.816 / 46.6 | element 12 |
| 22 | 47.87 | 5.7 | 1.4875 / 70.2 | element 13 |
| 23 | -12.51 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 92.742 | 9.961E-06 | -4.189E-09 | 1.708E-12 | 3.195E-15 | -8.084E-18 |
| 2 | -1.312 | -2.87E-07 | 1.001E-08 | -3.825E-11 | 2.327E-13 | -3.265E-15 |
| 3 | 0 | -8.405E-05 | 4.895E-07 | -4.181E-11 | -4.41E-12 | 0 |
| 4 | 0 | -5.25E-08 | 8.808E-07 | -2.746E-09 | 2.641E-11 | 0 |
| 19 | 0 | 4.839E-06 | 8.16E-08 | 2.152E-09 | -5.264E-11 | 0 |
| 20 | 0 | 8.345E-05 | 1.723E-08 | 2.143E-09 | -6.931E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.17 | mm | 0.0367 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 12.75 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 17.72 | mm | 0.0709 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Half field at position 1: the patent prints the whole angle of 102.8 degrees.
- Surface 4: the patent prints A8 = 2.746E-09. With the minus sign, which was lost, the lens is as
  sharp at the edge of the field as examples 2 and 4, and the image height becomes the printed 11.15
  mm in all positions.
