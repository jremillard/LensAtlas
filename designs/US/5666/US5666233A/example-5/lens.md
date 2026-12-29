# Zoom lens, 5 elements, 38 to 105 mm, f/4.6 to 9.2

- lens: US5666233A/example-5
- source: US5666233A
- example: Example 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38 to 105
- f_number: 4.6 to 9.2
- half_field_deg: 29.6 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two-unit zoom lens system having a high
zoom ratio". It has 5 elements and 3 aspheric surfaces. The focal length is 38 to 105 mm at f/4.6 to
9.2, with a half field of 29.6 to 11.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 38 | 4.6 | 29.6 | 16.082 | 7.513304 |
| 2 | 63.2 | 6.5 | 18.85 | 7.549 | 31.27596 |
| 3 | 105 | 9.2 | 11.6 | 2.427 | 70.68974 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.676 | 2 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 48.306 | 1.9 | air | asphere |
| 3 | infinity | 2.8 | 1.834 / 37.16 | element 2 |
| 4 | 21.698 | 9.1 | 1.62041 / 60.27 | element 3 |
| 5 | -14.861 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -47.791 | 3 | 1.69895 / 30.12 | element 4, asphere |
| 8 | -28.022 | 4.9 | air |  |
| 9 | -12.369 | 1.8 | 1.7725 / 49.66 | element 5 |
| 10 | -57.93 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.0556E-04 | -3.206E-07 | -4.9931E-09 | 6.3447E-11 |
| 2 | 0 | -1.6884E-05 | 4.5572E-07 | -1.0141E-08 | 1.915E-10 |
| 7 | 0 | 3.1609E-05 | 2.4835E-07 | 2.6386E-10 | -1.4242E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.5 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 63.2 | mm | 0.253 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.3 | mm | 0.125 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.7 | mm | 0.283 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
