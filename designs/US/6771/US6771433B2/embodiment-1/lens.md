# Zoom lens, 8 elements, 4.33 to 10.18 mm, f/2.73 to 4

- lens: US6771433B2/embodiment-1
- source: US6771433B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.33 to 10.18
- f_number: 2.73 to 4
- half_field_deg: 40.3 to 19.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, variable magnification group, camera
unit and portable information terminal unit". It has 8 elements and 4 aspheric surfaces. The focal
length is 4.33 to 10.18 mm at f/2.73 to 4, with a half field of 40.3 to 19.19 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.33 | 2.73 | 40.3 | 11.86 | 1.46 | 3.57 | 0.995078 |
| 2 | 6.63 | not given | not given | 5.53 | 5.23 | 3.241 | 0.999838 |
| 3 | 10.18 | 4 | 19.19 | 1.4 | 10.81 | 2.731 | 0.999597 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.593 | 1.25 | 1.7725 / 49.62 | element 1 |
| 2 | 7.058 | 1.2 | air |  |
| 3 | 17.247 | 1.1 | 1.7433 / 49.33 | element 2 |
| 4 | 4.563 | 1.3 | air | asphere |
| 5 | 8.485 | 2.16 | 1.72825 / 28.32 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 5.283 | 2.61 | 1.72342 / 37.99 | element 4, asphere |
| 9 | -20.081 | 0.29 | air |  |
| 10 | -12.075 | 0.81 | 1.80518 / 26.46 | element 5 |
| 11 | 5.253 | 0.31 | air |  |
| 12 | 8.812 | 1.35 | 1.58913 / 61.25 | element 6 |
| 13 | 20.251 | 0.1 | air |  |
| 14 | 12.502 | 1.73 | 1.48749 / 70.44 | element 7 |
| 15 | -8.992 | d15 | air | asphere |
| 16 | 13.337 | 1.65 | 1.48749 / 70.44 | element 8, asphere |
| 17 | 463.779 | d17 | air |  |
| 18 | infinity | 3.25 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -1.2972E-03 | -5.09824E-05 | 1.81023E-06 | -2.10769E-07 | -4.76553E-09 | 8.28677E-10 | -2.4619E-11 | -4.19978E-18 |
| 8 | 0 | -1.98718E-04 | -9.47779E-06 | 2.05528E-06 | -1.77908E-07 | 0 | 0 | 0 | 0 |
| 15 | 0 | 5.86592E-04 | 3.85335E-05 | -2.22078E-06 | 1.73297E-07 | 0 | 0 | 0 | 0 |
| 16 | 0 | -1.9784E-04 | 1.55183E-05 | -1.27195E-06 | 4.39912E-08 | 0 | 0 | 0 | 0 |

| surface | A18 |
|---|---|
| 4 | -4.19978E-18 |
| 8 | 0 |
| 15 | 0 |
| 16 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.33 | mm | 0.0173 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 6.63 | mm | 0.0265 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 10.18 | mm | 0.0407 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A8 of surface 15: the patent prints +2.22078 x 10^-6 here. Embodiments 12 and 18 print the same
  lens again, with a minus sign, and only with it do the rays on the axis meet well.
- A18 of surface 4: 10^-18 here and in Embodiment 18, 10^-13 in Embodiment 12. The larger one fits
  the other embodiments better, the difference is small.
- The table of the variable spaces prints f = 4.83 for the first position, a misprint of 4.33.
