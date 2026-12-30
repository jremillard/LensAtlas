# Zoom lens, 10 elements, 6.34 to 17.93 mm, f/3.59 to 4.27

- lens: US7068429B1/embodiment-4
- source: US7068429B1
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.34 to 17.93
- f_number: 3.59 to 4.27
- half_field_deg: 31.3 to 11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom optical system with a vibration correction
function and imaging device using the zoom optical system". It has 10 elements and 6 aspheric
surfaces. The focal length is 6.34 to 17.93 mm at f/3.59 to 4.27, with a half field of 31.3 to 11
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.34 | 3.59 | 31.3 | 0.23 | 6.79 | 5.29 | 9.8 | 0.009219 |
| 2 | 17.93 | 4.27 | 11 | 6.8 | 0.21 | 1.93 | 13.16 | 0.040953 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.8917 | 0.76 | 1.92286 / 20.9 | element 1 |
| 2 | 10.9715 | 2.09 | air |  |
| 3 | infinity | 8.1 | 1.83481 / 42.7 |  |
| 4 | infinity | 0.05 | air |  |
| 5 | infinity | 1.25 | 1.7552 / 27.5 | element 2 |
| 6 | -37.2448 | 0.1 | air |  |
| 7 | 14.0779 | 2.35 | 1.58809 / 60.4 | element 3, asphere |
| 8 | -19.1783 | d8 | air | asphere |
| 9 | 58.3809 | 0.58 | 1.72916 / 54.7 | element 4 |
| 10 | 8.3596 | 1.09 | air |  |
| 11 | -9.2871 | 0.6 | 1.804 / 46.6 | element 5 |
| 12 | 12.968 | 1.55 | 1.92286 / 18.9 | element 6 |
| 13 | -168.8569 | d13 | air |  |
| 14 | 8.6331 | 1.25 | 1.51007 / 56.2 | element 7, asphere |
| 15 | -76.064 | 0.5 | air | asphere |
| 16 | infinity | d16 | air | stop |
| 17 | 5.8907 | 2.01 | 1.83481 / 42.7 | element 8 |
| 18 | -74.806 | 0.59 | 1.84666 / 23.8 | element 9 |
| 19 | 4.5889 | 0.24 | air |  |
| 20 | 5.6911 | 1.6 | 1.5153 / 62.8 | element 10, asphere |
| 21 | 26.068 | d21 | air | asphere |
| 22 | infinity | 0.83 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 7 | -0.0957614 | 2.4520549E-04 | -7.9692904E-05 | -2.8018362E-05 | 5.0025113E-06 | 9.0331766E-08 | 6.6795346E-08 | -6.6889889E-09 |
| 8 | -0.0229428 | 4.4513947E-04 | -1.8004757E-04 | 6.2236853E-06 | 4.837846E-06 | -6.415753E-08 | 3.0444581E-08 | -1.377677E-08 |
| 14 | 0.132941 | 0 | 6.8550321E-05 | 0 | 3.8417326E-06 | 0 | 2.0596064E-06 | 0 |
| 15 | -0.0012606 | 0 | 3.6694963E-04 | 0 | 2.7410339E-05 | 0 | -1.8018674E-06 | 0 |
| 20 | 0.7000254 | 2.4261209E-04 | 5.37201E-04 | 8.8773062E-06 | 3.0577261E-05 | 2.3271041E-07 | 2.6163662E-06 | 3.5827687E-11 |
| 21 | 0.0333767 | -1.003536E-04 | 2.7951369E-03 | -7.2485598E-05 | 7.3517201E-05 | -4.8998957E-07 | 1.087563E-05 | -1.0550646E-09 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 7 | -1.4118112E-09 | -3.7172727E-10 | -2.5741176E-11 |
| 8 | -2.5760713E-09 | -1.0405539E-10 | 7.5729919E-12 |
| 14 | -1.0909457E-07 | 0 | 0 |
| 15 | 9.3620748E-08 | 0 | 0 |
| 20 | 7.2786675E-08 | -5.1735533E-11 | 1.6894719E-13 |
| 21 | 1.8032897E-07 | -1.7358934E-10 | -2.5370451E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.34 | mm | 0.0254 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 17.93 | mm | 0.0717 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
