# Zoom lens, 16 elements, 22.5 to 215 mm, f/4.1 to 5.8

- lens: US5973854A/embodiment-4
- source: US5973854A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.5 to 215
- f_number: 4.1 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 16 elements and 3
aspheric surfaces. The focal length is 22.5 to 215 mm at f/4.1 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 22.5 | 4.1 | not given | 0.899 | 25.382 | 3.86 | 1 | 30.638247 |
| 2 | 68.2 | 5.5 | not given | 22.153 | 12.193 | 1.1 | 9.928 | 51.975485 |
| 3 | 215 | 5.8 | not given | 47.451 | 0.7 | 1.066 | 21.615 | 51.675226 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.735 | 0.95 | 1.85026 / 32.15 | element 1 |
| 2 | 56.594 | 7.14 | 1.4931 / 83.58 | element 2 |
| 3 | -400.314 | 0.1 | air |  |
| 4 | 49.902 | 5.1 | 1.4931 / 83.58 | element 3 |
| 5 | 201.322 | d5 | air |  |
| 6 | 80.816 | 0.95 | 1.8075 / 35.43 | element 4, asphere |
| 7 | 16.132 | 6.57 | air |  |
| 8 | -34.551 | 0.95 | 1.56873 / 63.1 | element 5 |
| 9 | 52.109 | 0.1 | air |  |
| 10 | 27.252 | 3.83 | 1.7985 / 22.6 | element 6 |
| 11 | -53.451 | 1.4 | air |  |
| 12 | -24.606 | 0.95 | 1.78831 / 47.32 | element 7 |
| 13 | 193.497 | d13 | air | stop |
| 14 | infinity | 0.1 | air |  |
| 15 | 14.769 | 5.77 | 1.48749 / 70.44 | element 8 |
| 16 | -37.788 | 0.1 | air |  |
| 17 | 18.837 | 2.54 | 1.48749 / 70.44 | element 9 |
| 18 | 13997.761 | 1.44 | air |  |
| 19 | -21.158 | 0.95 | 1.80741 / 31.59 | element 10 |
| 20 | 46.332 | d20 | air |  |
| 21 | 34.358 | 3.25 | 1.51823 / 58.96 | element 11 |
| 22 | -18.645 | 0.1 | air |  |
| 23 | -26.459 | 1.68 | 1.80518 / 25.43 | element 12 |
| 24 | -17.522 | 0.1 | air |  |
| 25 | -24.716 | 0.95 | 1.7725 / 49.77 | element 13, asphere |
| 26 | 31.031 | 0.1 | air | asphere |
| 27 | 15.216 | 1.09 | 1.5168 / 64.2 | element 14 |
| 28 | 16.756 | d28 | air |  |
| 29 | 22.882 | 0.9 | 1.85 / 40.04 | element 15 |
| 30 | 19.232 | 0.5 | air |  |
| 31 | 20.841 | 2.8 | 1.55232 / 63.42 | element 16 |
| 32 | 51.194 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 3.5804E-06 | -2.6375E-08 | 7.037E-10 | -9.2104E-12 | 6.6673E-14 | -2.3702E-16 | 3.2665E-19 |
| 25 | 0 | -3.1615E-05 | -3.2752E-07 | -1.0688E-08 | -2.0845E-11 | 1.6308E-12 | 3.8056E-14 | -6.2701E-16 |
| 26 | 0 | 7.1389E-05 | 5.7136E-08 | -1.1126E-08 | 2.5719E-11 | 2.3666E-12 | 1.2981E-14 | -4.3066E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.5 | mm | 0.09 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 68.2 | mm | 0.273 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 215 | mm | 0.86 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
