# Zoom lens, 17 elements, 16.53 to 33.91 mm, f/2.9

- lens: US7593171B2/example-2
- source: US7593171B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.53 to 33.91
- f_number: 2.9
- half_field_deg: 52.6 to 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 17 elements and 4 aspheric surfaces. The focal length is 16.53 to 33.91
mm at f/2.9, with a half field of 52.6 to 32.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d16 | d23 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 16.53 | 2.9 | 52.6 | 26.31 | 0.11 | 9.55 | 38.536689 |
| 2 | 24.21 | 2.9 | 41.85 | 10.54 | 5.32 | 5.53 | 45.472961 |
| 3 | 33.91 | 2.9 | 32.5 | 1.51 | 10.67 | 0.18 | 55.248722 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 302.188 | 2.4 | 1.772499 / 49.6 | element 1, asphere |
| 2 | 21.853 | 9.23 | air | asphere |
| 3 | 180.071 | 1.6 | 1.772499 / 49.6 | element 2 |
| 4 | 35.664 | 0.16 | 1.5164 / 52.2 | element 3 |
| 5 | 45.853 | 5.54 | air | asphere |
| 6 | -87.571 | 1.6 | 1.43875 / 95 | element 4 |
| 7 | 76.295 | 0.15 | air |  |
| 8 | 41.899 | 4.5 | 1.7495 / 35.3 | element 5 |
| 9 | 286.166 | d9 | air |  |
| 10 | 53.724 | 1 | 1.805181 / 25.4 | element 6 |
| 11 | 24.402 | 5.4 | 1.54072 / 47.2 | element 7 |
| 12 | -374.414 | 0.15 | air |  |
| 13 | 99.769 | 2.55 | 1.772499 / 49.6 | element 8 |
| 14 | -202.964 | 4.58 | air |  |
| 15 | 59.805 | 3.8 | 1.622992 / 58.2 | element 9 |
| 16 | -81.518 | d16 | air |  |
| 17 | infinity | 1.9 | air | stop |
| 18 | -110.315 | 1.4 | 1.882997 / 40.8 | element 10 |
| 19 | 97.902 | 2.4 | air |  |
| 20 | -38.618 | 1.1 | 1.762001 / 40.1 | element 11 |
| 21 | 23.009 | 5.5 | 1.84666 / 23.8 | element 12 |
| 22 | -83.804 | 1.23 | air |  |
| 23 | infinity | d23 | air |  |
| 24 | 32.726 | 8.5 | 1.496999 / 81.5 | element 13 |
| 25 | -21.203 | 1.2 | 1.84666 / 23.9 | element 14 |
| 26 | -33.378 | 0.2 | air |  |
| 27 | 567.032 | 1.2 | 1.834 / 37.2 | element 15 |
| 28 | 20.909 | 6.95 | 1.496999 / 81.5 | element 16 |
| 29 | -107.978 | 0.2 | air |  |
| 30 | 208.203 | 2.9 | 1.6779 / 55.3 | element 17 |
| 31 | -123.589 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.58712E-05 | -2.57625E-08 | 3.5836E-11 | -2.95313E-14 | 1.04808E-17 |
| 2 | 0 | -3.16508E-07 | -8.41156E-09 | 1.60037E-11 | -1.35104E-14 | 0 |
| 5 | 0 | 1.79467E-05 | 4.22926E-10 | -1.14111E-10 | 2.92671E-13 | -3.20951E-16 |
| 31 | 0 | 6.8669E-06 | -2.39168E-10 | 2.48158E-11 | 1.00078E-13 | -5.30814E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.53 | mm | 0.0661 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 24.21 | mm | 0.0968 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 33.91 | mm | 0.136 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
