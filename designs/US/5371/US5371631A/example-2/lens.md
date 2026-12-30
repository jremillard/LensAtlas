# Zoom lens, 9 elements, 21.01 to 34.99 mm, f/3.5 to 4.5

- lens: US5371631A/example-2
- source: US5371631A
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 21.01 to 34.99
- f_number: 3.5 to 4.5
- half_field_deg: 46.06 to 32.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide angle zoom lens system". It has 9
elements and 3 aspheric surfaces. The focal length is 21.01 to 34.99 mm at f/3.5 to 4.5, with a half
field of 46.06 to 32.51 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 21.01 | 3.5 | 46.06 | 1 | 10.606 | 3.897478 |
| 2 | 27.1 | 4 | 39.71 | 2.206 | 5.098 | 13.514645 |
| 3 | 34.99 | 4.5 | 32.51 | 1.366 | 1 | 25.502443 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.2863 | 2.048 | 1.6516 / 58.52 | element 1 |
| 2 | 15.7687 | 3.1 | air | asphere |
| 3 | 23.668 | 5.424 | 1.69895 / 30.12 | element 2 |
| 4 | 381.9039 | 2.147 | air |  |
| 5 | -79.2014 | 1.839 | 1.7555 / 25.07 | element 3 |
| 6 | 44.9416 | 3.494 | 1.788 / 47.38 | element 4 |
| 7 | -105.1354 | d7 | air |  |
| 8 | 24.2789 | 2.106 | 1.6968 / 56.49 | element 5 |
| 9 | -33.2704 | 0.394 | air |  |
| 10 | -16.8552 | 3.119 | 1.5927 / 35.29 | element 6 |
| 11 | 32.5483 | 0.47 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 70.9693 | 3.409 | 1.6968 / 56.49 | element 7 |
| 14 | -14.6882 | d14 | air | asphere |
| 15 | -27.0589 | 2.579 | 1.6583 / 57.33 | element 8 |
| 16 | -16.3183 | 3.312 | air | asphere |
| 17 | -11.625 | 1.7 | 1.6968 / 56.49 | element 9 |
| 18 | -135.7542 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 1.082E-05 | 7.0608E-09 | 2.3884E-10 |
| 14 | 0 | 5.3561E-05 | 1.3601E-07 | 1E-09 |
| 16 | 0 | -2.5693E-05 | 7.8095E-09 | 1.6208E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.01 | mm | 0.084 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 27.1 | mm | 0.108 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 34.99 | mm | 0.14 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A4 of surface 16: the patent prints 2.5693e-05. With that number rays don't focus. With the
  opposite sign they do, at all positions, so the printed number is a misprint and -2.5693e-05 is
  used.
