# Zoom lens, 8 elements, 11.001 to 36.991 mm, f/1.868 to 5.344

- lens: US8842210B2/embodiment-3
- source: US8842210B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.001 to 36.991
- f_number: 1.868 to 5.344
- half_field_deg: 32.848 to 12.049
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image capturing apparatus". It has 8
elements and 8 aspheric surfaces. The focal length is 11.001 to 36.991 mm at f/1.868 to 5.344, with
a half field of 32.85 to 12.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d14 | d16 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 11.001 | 1.868 | 32.848 | 26.354 | 0.7 | 4.682 | 5.083 | 0.02468 |
| 2 | 19.6216 | 3.1324 | 21.69 | 10.549 | 2.334 | 10.53 | 4.77 | 0.021364 |
| 3 | 36.991 | 5.344 | 12.049 | 2.743 | 2.2 | 26.92 | 3.412 | -0.021095 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -110.6651 | 0.5 | 1.851348 / 40.1045 | element 1, asphere |
| 2 | 15.3496 | 4.03 | air | asphere |
| 3 | 23.2119 | 2.071 | 2.0027 / 19.317 | element 2 |
| 4 | 45.0018 | d4 | air |  |
| 5 | 11.6328 | 3.15 | 1.77376 / 47.167 | element 3, asphere |
| 6 | 89.5151 | 0.114 | air | asphere |
| 7 | 18.0274 | 3.77 | 1.83481 / 42.7207 | element 4 |
| 8 | -35.8276 | 0.86 | 1.74901 / 26.3211 | element 5 |
| 9 | 7.0945 | 2.099 | air |  |
| 10 | 14.8808 | 2.5 | 1.536 / 56 | element 6 |
| 11 | -69.3404 | d11 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | 15.9495 | 2.256 | 1.592014 / 67.0227 | element 7, asphere |
| 14 | 8.598 | d14 | air | asphere |
| 15 | 39.6727 | 3.5 | 1.592014 / 67.0227 | element 8, asphere |
| 16 | -27.3308 | d16 | air | asphere |
| 17 | infinity | 0.3 | 1.516798 / 64.1983 |  |
| 18 | infinity | 0.15 | air |  |
| 19 | infinity | 0.5 | 1.556708 / 58.5624 |  |
| 20 | infinity | 1 | air |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.33658E-05 | 2.99644E-07 | -1.30761E-09 | 2.24873E-12 |
| 2 | 0 | -4.26426E-05 | 1.89583E-07 | 5.93809E-11 | -4.16583E-12 |
| 5 | 0 | -5.76019E-05 | 1.07946E-07 | -1.02566E-08 | 1.59268E-10 |
| 6 | 0 | -3.27108E-06 | 3.73169E-07 | -5.67274E-09 | 1.45302E-10 |
| 13 | 0 | -4.04314E-04 | 2.17415E-06 | 2.12322E-07 | -5.80455E-09 |
| 14 | 0 | -6.24948E-04 | 8.63458E-06 | -4.88741E-07 | 1.39341E-08 |
| 15 | 0 | 2.74349E-05 | -7.95024E-07 | 2.11429E-09 | 5.78434E-11 |
| 16 | 0 | 6.79183E-05 | -1.70419E-06 | 1.00861E-08 | 4.19559E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.001 | mm | 0.044 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 19.6216 | mm | 0.0785 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 36.991 | mm | 0.148 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints D14 as 9.764 and 26.137 at positions 2 and 3. With these the focal lengths are 2
  % too short and the focus 0.4 mm off. With 10.53 and 26.92, as in the table here, focal length and
  focus both agree, so the printed numbers are taken as wrong.
