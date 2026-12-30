# Zoom lens, 12 elements, 4.6 to 43.7 mm, f/3.43 to 5.83

- lens: US8599492B2/example-4
- source: US8599492B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.6 to 43.7
- f_number: 3.43 to 5.83
- half_field_deg: 41 to 5.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens". It has 12 elements and 5
aspheric surfaces. The focal length is 4.6 to 43.7 mm at f/3.43 to 5.83, with a half field of 41
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.6 | 3.43 | 41 | 0.63 | 18.04 | 2.23 | 3.11 | 1.017658 |
| 2 | 14.2 | 4.73 | 16 | 8.04 | 5.15 | 2.61 | 7.89 | 1.021507 |
| 3 | 43.7 | 5.83 | 5.5 | 19.13 | 1.05 | 11.68 | 3.64 | 1.009418 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.677 | 0.7 | 1.92286 / 20.8 | element 1 |
| 2 | 16.177 | 0.01 | 1.514 / 42.8 | element 2 |
| 3 | 16.177 | 3.73 | 1.496997 / 81.6 | element 3 |
| 4 | -128.626 | d4 | air | asphere |
| 5 | -159.422 | 0.7 | 1.903658 / 31.3 | element 4 |
| 6 | 7.081 | 3.65 | air |  |
| 7 | -22 | 0.55 | 1.496997 / 81.6 | element 5 |
| 8 | 9.491 | 0.01 | 1.514 / 42.8 | element 6 |
| 9 | 9.491 | 1.73 | 1.92286 / 20.8 | element 7 |
| 10 | 39.717 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 4.356 | 4.6 | 1.617998 / 63.3 | element 8 |
| 13 | -6.165 | 0.01 | 1.514 / 42.8 | element 9 |
| 14 | -6.165 | 0.5 | 1.903658 / 31.3 | element 10 |
| 15 | 18.318 | 0.73 | air |  |
| 16 | 6.021 | 1.03 | 1.883 / 40.8 | element 11, asphere |
| 17 | 5.631 | d17 | air | asphere |
| 18 | 11.817 | 1.55 | 1.496997 / 81.6 | element 12, asphere |
| 19 | 415.766 | d19 | air | asphere |
| 20 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 1.065E-05 | 2.877E-08 | -9.368E-10 | 1.076E-11 | -4.761E-14 |
| 16 | 0 | -5.804E-03 | -7.991E-04 | 1.242E-05 | -7.317E-06 | 0 |
| 17 | 0 | -4.181E-03 | -8.608E-04 | 4.796E-05 | 0 | 0 |
| 18 | 0 | -6.299E-04 | 6.833E-05 | -2.418E-06 | 0 | 0 |
| 19 | 0 | -7.35E-04 | 6.507E-05 | -1.989E-06 | -1.485E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.001 | mm | 0.022 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 14.2 | mm | 0.0568 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.001 | mm | 0.027 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 43.7 | mm | 0.175 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.001 | mm | 0.0219 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
