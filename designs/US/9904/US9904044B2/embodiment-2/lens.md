# Zoom lens, 16 elements, 15.5 to 46.5 mm, f/2.7

- lens: US9904044B2/embodiment-2
- source: US9904044B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.5 to 46.5
- f_number: 2.7
- half_field_deg: 43.68 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 16 elements and 3 aspheric surfaces. The focal length is 15.5 to 46.5 mm
at f/2.7, with a half field of 43.68 to 17.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11, not marked in this table. Surfaces 11 and 17 are plane surfaces in air. The first
  is taken as the stop, as in the other embodiments of the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d10 | d17 | d20 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.5 | 2.7 | 43.68 | 54.69 | 0.62 | 0 | 17.47 | 0.39 | 40.006432 |
| 2 | 27 | 2.7 | 28.73 | 22.82 | 15.33 | 17.17 | 15 | 2.86 | 40.004809 |
| 3 | 46.5 | 2.7 | 17.65 | 8.77 | 9.45 | 37.11 | 6.13 | 11.73 | 39.977548 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.61 | 2 | 1.618 / 63.33 | element 1, asphere |
| 2 | 25.663 | 29.11 | air |  |
| 3 | -64.303 | 1.5 | 1.688931 / 31.07 | element 2 |
| 4 | 38.21 | 8.2 | 1.761821 / 26.52 | element 3 |
| 5 | 7032.775 | d5 | air |  |
| 6 | 71.196 | 1.5 | 1.8 / 29.84 | element 4 |
| 7 | 40.515 | 9.25 | 1.51633 / 64.14 | element 5 |
| 8 | -92.106 | d8 | air |  |
| 9 | 52.192 | 8.27 | 1.43875 / 94.93 | element 6, asphere |
| 10 | -62.342 | d10 | air | asphere |
| 11 | infinity | 2.25 | air |  |
| 12 | -44.095 | 1 | 1.6779 / 55.34 | element 7 |
| 13 | 25.191 | 3.21 | 1.805181 / 25.42 | element 8 |
| 14 | 172.645 | 1.2 | air |  |
| 15 | -95.195 | 1 | 1.563839 / 60.67 | element 9 |
| 16 | 71.541 | 2.64 | air |  |
| 17 | infinity | d17 | air |  |
| 18 | 87.917 | 6.68 | 1.496999 / 81.54 | element 10 |
| 19 | -22.325 | 1 | 1.567322 / 42.8 | element 11 |
| 20 | -48.853 | d20 | air |  |
| 21 | 137.912 | 3.68 | 1.696797 / 55.53 | element 12 |
| 22 | -66.88 | 0.47 | air |  |
| 23 | 37.293 | 5.44 | 1.496999 / 81.54 | element 13 |
| 24 | -81.948 | 1.42 | 1.772499 / 49.6 | element 14 |
| 25 | 31.067 | 4 | air |  |
| 26 | 37.971 | 7.07 | 1.43875 / 94.93 | element 15 |
| 27 | -31.802 | 1 | 1.698947 / 30.13 | element 16 |
| 28 | -126.994 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 4.43141 | 2.11208E-06 | 4.04346E-10 | -1.01973E-12 | 9.65526E-16 | -2.57329E-19 |
| 9 | -2.70928 | 7.09063E-07 | 3.32149E-09 | -4.15992E-11 | 1.59397E-13 | -2.27454E-16 |
| 10 | -1.00005 | 2.18074E-07 | 2.07516E-09 | -3.06266E-11 | 1.23962E-13 | -1.87509E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.5 | mm | 0.062 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40 | mm | 0.16 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 27 | mm | 0.108 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40 | mm | 0.16 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 46.5 | mm | 0.186 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40 | mm | 0.16 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
