# Zoom lens, 6 elements, 5.15 to 28 mm, f/3.5 to 7.1

- lens: US8861093B2/example-2
- source: US8861093B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 28
- f_number: 3.5 to 7.1
- half_field_deg: 32.91 to 7.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the same". It has 6 elements and 5 aspheric surfaces. The focal length is 5.15 to 28 mm at
f/3.5 to 7.1, with a half field of 32.91 to 7.88 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.94 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 5.15 | 3.5 | 32.91 | 16.71 | 3.94 | 2.75 |
| 2 | 14.44 | 5.5 | 15.02 | 3.87 | 13.17 | 2.32 |
| 3 | 28 | 7.1 | 7.88 | 0.36 | 25.8 | 2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -200.369 | 0.7 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 7.341 | 1.88 | air | asphere |
| 3 | 9.027 | 1.45 | 1.92286 / 18.9 | element 2 |
| 4 | 13.985 | d4 | air |  |
| 5 | 6.865 | 1.26 | 1.61881 / 63.9 | element 3, asphere |
| 6 | -40.897 | 0.1 | air | asphere |
| 7 | 7.42 | 2.27 | 1.83481 / 42.7 | element 4, asphere |
| 8 | -5.252 | 0.34 | 1.738 / 32.3 | element 5 |
| 9 | 3.812 | 1.05 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 49.186 | 1.55 | 1.713 / 53.9 | element 6 |
| 12 | -20.077 | d12 | air |  |
| 13 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 14 | infinity | 0.78 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.93428E-04 | 4.6272E-06 | -2.39825E-07 | 3.89688E-09 | -2.57932E-11 |
| 2 | 0.0176121 | 1.59556E-04 | 1.56727E-05 | -6.44288E-07 | 1.96194E-08 | -3.58599E-10 |
| 5 | 1.01292 | -4.98722E-04 | 7.46824E-05 | -3.05102E-06 | -8.70046E-08 | 0 |
| 6 | 7.96479 | 6.28257E-04 | 9.22628E-05 | -8.70775E-06 | 0 | 0 |
| 7 | -0.0194418 | -7.50433E-05 | -1.05487E-05 | -6.37663E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.78 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 14.44 | mm | 0.0578 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 28 | mm | 0.112 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
