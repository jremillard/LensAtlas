# Zoom lens, 13 elements, 4.82 to 102.54 mm, f/1.67 to 3.28

- lens: US9069155B2/example-3
- source: US9069155B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.82 to 102.54
- f_number: 1.67 to 3.28
- half_field_deg: 31.15 to 1.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 4 aspheric surfaces. The focal length is 4.82 to 102.54 mm at f/1.67 to 3.28, with a
half field of 31.15 to 1.6 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 4.82 | 1.67 | 31.15 | 0.65 | 24.85 | 8.06 | 10.07 |
| 2 | 102.54 | 3.28 | 1.6 | 24 | 1.5 | 14.78 | 3.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.7258 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 31.468 | 5.51 | 1.497 / 81.5 | element 2 |
| 3 | 180.7851 | 0.1 | air |  |
| 4 | 38.3981 | 3.85 | 1.497 / 81.5 | element 3 |
| 5 | 214.4163 | 0.1 | air |  |
| 6 | 28.185 | 3.65 | 1.72916 / 54.7 | element 4 |
| 7 | 69.4144 | d7 | air |  |
| 8 | 58.5203 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 5.7994 | 2.99 | air |  |
| 10 | -80.4441 | 0.61 | 1.90366 / 31.3 | element 6 |
| 11 | 8.141 | 3.05 | 1.92286 / 18.9 | element 7 |
| 12 | infinity | 0.1 | air |  |
| 13 | 31.6059 | 1.1 | 1.53389 / 56 | element 8, asphere |
| 14 | 30.7974 | d14 | air | asphere |
| 15 | infinity | 1.4 | air | stop |
| 16 | 9.3502 | 3.05 | 1.80348 / 40.5 | element 9, asphere |
| 17 | 30.7059 | 0.79 | air | asphere |
| 18 | 10.3796 | 0.6 | 1.94595 / 18 | element 10 |
| 19 | 7.0036 | d19 | air |  |
| 20 | 18.071 | 2.52 | 1.48749 / 70.2 | element 11 |
| 21 | -18.071 | 0.65 | air |  |
| 22 | -9.9016 | 0.55 | 1.92286 / 20.9 | element 12 |
| 23 | -14.6719 | 0.1 | air |  |
| 24 | infinity | 1.89 | 1.62041 / 60.3 | element 13 |
| 25 | -15.0932 | d25 | air |  |
| 26 | infinity | 1.7 | 1.5168 / 64.2 |  |
| 27 | infinity | 1.95 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | 1.7419007 | -5.2359383E-03 | 1.4971721E-03 | 4.6523123E-05 | -1.0000266E-04 | 1.3677271E-05 | 2.0091869E-06 | -8.8109492E-07 |
| 14 | 0.433056 | -5.4234803E-03 | 1.7173315E-03 | -3.7957956E-04 | 5.713389E-05 | -5.9353837E-06 | -1.5544458E-06 | 3.392862E-07 |
| 16 | -0.1113991 | 2.2615668E-04 | -4.1248257E-05 | 8.7632146E-07 | 1.683101E-06 | -2.5972466E-07 | -7.5128394E-08 | 2.8500357E-08 |
| 17 | 0.0062459 | 3.3012895E-04 | 4.9825118E-05 | 4.7147813E-06 | -3.342545E-06 | 7.922274E-07 | -6.0378299E-09 | -7.8511023E-09 |

| surface | A10 |
|---|---|
| 13 | 9.1289923E-08 |
| 14 | -4.3765378E-09 |
| 16 | -2.4785133E-09 |
| 17 | -1.442507E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.82 | mm | 0.0193 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 102.54 | mm | 0.41 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
