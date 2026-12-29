# Zoom lens, 13 elements, 30.28 to 77.75 mm, f/4.65 to 6.4

- lens: US5194991A/embodiment-4
- source: US5194991A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 30.28 to 77.75
- f_number: 4.65 to 6.4
- half_field_deg: 35.55 to 15.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 13 elements and
2 aspheric surfaces. The focal length is 30.28 to 77.75 mm at f/4.65 to 6.4, with a half field of
35.55 to 15.55 degrees. The table gives 2 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d21 | d27 |
|---|---|---|---|---|---|---|
| 1 | 30.28 | 4.65 | 35.55 | 1.83 | 14.06 | 7.239652 |
| 2 | 77.75 | 6.4 | 15.55 | 18.85 | 0.25 | 45.81367 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 213.866 | 1.4 | 1.834 / 37.16 | element 1 |
| 2 | 23.802 | 0.644 | air |  |
| 3 | 24.368 | 4.925 | 1.603 / 65.48 | element 2 |
| 4 | 138.748 | 0.202 | air |  |
| 5 | 33.25 | 4.8 | 1.56013 / 46.99 | element 3 |
| 6 | -97.172 | d6 | air |  |
| 7 | -18.441 | 1.4 | 1.795 / 45.29 | element 4 |
| 8 | 29.933 | 0.55 | air |  |
| 9 | 27.842 | 2.5 | 1.80518 / 25.43 | element 5 |
| 10 | -74.08 | 0.497 | air |  |
| 11 | -71.028 | 1.4 | 1.6968 / 56.49 | element 6 |
| 12 | -75.082 | 1 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | -89.766 | 2.25 | 1.5927 / 35.29 | element 7, asphere |
| 15 | -18.567 | 0.2 | air |  |
| 16 | 48.14 | 2.5 | 1.71285 / 43.19 | element 8 |
| 17 | -28.862 | 0.883 | air |  |
| 18 | -12.9 | 1.25 | 1.74077 / 27.79 | element 9 |
| 19 | 30.695 | 0.354 | air |  |
| 20 | 34.411 | 3.25 | 1.603 / 65.48 | element 10 |
| 21 | -13.25 | d21 | air |  |
| 22 | -31.731 | 2.35 | 1.80518 / 25.43 | element 11 |
| 23 | -20.093 | 0.15 | air |  |
| 24 | -35.315 | 1.14 | 1.735 / 49.82 | element 12 |
| 25 | -40.911 | 4.06 | air |  |
| 26 | -15.179 | 1.1 | 1.72916 / 54.68 | element 13, asphere |
| 27 | 641.494 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -4.1714E-06 | 4.2167E-08 | 9.213E-10 | 1.7517E-11 |
| 26 | 0 | 8.3684E-06 | 7.453E-08 | -4.143E-10 | 3.2416E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.28 | mm | 0.121 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 77.75 | mm | 0.311 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
