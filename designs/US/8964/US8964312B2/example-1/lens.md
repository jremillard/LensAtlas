# Camera lens, 8 elements, 18.176 mm, f/2.06

- lens: US8964312B2/example-1
- source: US8964312B2
- example: Example 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.176
- f_number: 2.06
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 4 aspheric surfaces. The focal length is 18.176 mm at f/2.06.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -127.7261 | 1 | 1.517417 / 52.43 | element 1 |
| 2 | 10.3754 | 3.75 | air |  |
| 3 | 22.3303 | 2.4 | 1.834 / 37.16 | element 2 |
| 4 | infinity | 2.51 | air |  |
| 5 | infinity | 3.7 | air | stop |
| 6 | 33.4959 | 0.86 | 1.647689 / 33.79 | element 3 |
| 7 | 9.796 | 5.5 | 1.804 / 46.57 | element 4 |
| 8 | -27.8872 | 0.47 | air |  |
| 9 | 29.25 | 2.4 | 1.8061 / 40.73 | element 5, asphere |
| 10 | -130.846 | 0.4 | air | asphere |
| 11 | infinity | 0.8 | 1.92286 / 18.9 | element 6 |
| 12 | 16.6589 | 2.51 | air |  |
| 13 | -7.2118 | 1.9 | 1.805004 / 40.98 | element 7, asphere |
| 14 | -12 | 0.87 | air | asphere |
| 15 | 52.4207 | 5.8 | 1.834807 / 42.71 | element 8 |
| 16 | -29.8692 | 6.71 | air |  |
| 17 | infinity | 2.7 | 1.51633 / 64.14 |  |
| 18 | infinity | 3.499579 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 9 | 2.78304655 | -2.53595966E-05 | 5.91514146E-05 | -4.93656786E-05 | 4.7515345E-06 | 7.34091959E-07 | 2.19092014E-07 | -1.01933177E-07 |
| 10 | -1499.83281901 | 3.99685295E-04 | -2.61954183E-04 | 8.54474233E-06 | 1.35531333E-05 | -1.33495869E-06 | -7.65249439E-08 | -2.67058977E-08 |
| 13 | -11.99999182 | 1.44873607E-03 | -4.57007497E-03 | 1.22220936E-03 | -8.81849829E-05 | -3.13466545E-06 | -8.63636316E-07 | 3.14898636E-07 |
| 14 | -11.03456826 | 6.08341085E-04 | -5.87639667E-04 | 1.76418852E-04 | -7.540734E-06 | -1.38246135E-06 | 2.08740129E-07 | 4.01946484E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 9 | 4.87556962E-09 | 6.30048753E-10 | 9.55609385E-11 | -5.3209767E-12 | -6.34524093E-12 | 7.81178659E-13 | -1.86432156E-14 |
| 10 | 7.34713251E-09 | 2.29305258E-10 | -4.25150935E-11 | -2.16472161E-12 | -4.08200802E-12 | 4.73756578E-13 | 4.03970404E-15 |
| 13 | -1.63434945E-08 | -8.44979403E-10 | 2.11519332E-11 | 0 | 0 | 0 | 0 |
| 14 | -2.05178639E-08 | 2.61661033E-09 | -1.08213936E-10 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.176 | mm | 0.0727 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
