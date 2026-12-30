# Zoom lens, 11 elements, 1 to 15.66 mm, f/1.65 to 2.64

- lens: US6084722A/example-6
- source: US6084722A
- example: Example 6 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 15.66
- f_number: 1.65 to 2.64
- half_field_deg: 27.95 to 1.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type and image pickup
apparatus". It has 11 elements and 2 aspheric surfaces. The focal length is 1 to 15.66 mm at f/1.65
to 2.64, with a half field of 27.95 to 1.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d21 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 27.95 | 0.16 | 6.89 | 1.82 | 0.71 | 0.2208161 |
| 2 | 7.19 | not given | not given | 5.7 | 1.35 | 0.89 | 1.64 | 0.2173314 |
| 3 | 15.66 | 2.64 | 1.95 | 6.76 | 0.3 | 1.85 | 0.68 | 0.1978217 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.714 | 0.3 | 1.84666 / 23.8 | element 1 |
| 2 | 7.136 | 0.99 | 1.603112 / 60.6 | element 2 |
| 3 | -51.086 | 0.04 | air |  |
| 4 | 5.92 | 0.57 | 1.719995 / 50.2 | element 3 |
| 5 | 12.643 | d5 | air |  |
| 6 | 7.052 | 0.16 | 1.882997 / 40.8 | element 4 |
| 7 | 1.416 | 0.65 | air |  |
| 8 | -3.882 | 0.14 | 1.804 / 46.6 | element 5 |
| 9 | 11.703 | 0.11 | air |  |
| 10 | 3.449 | 0.58 | 1.84666 / 23.8 | element 6 |
| 11 | -8.202 | 0.06 | air |  |
| 12 | -5.905 | 0.14 | 1.772499 / 49.6 | element 7 |
| 13 | 95.839 | d13 | air |  |
| 14 | infinity | 3.5 | air | stop |
| 15 | 6.9 | 0.62 | 1.583126 / 59.4 | element 8, asphere |
| 16 | -116.6 | d16 | air |  |
| 17 | 10.882 | 0.53 | 1.583126 / 59.4 | element 9, asphere |
| 18 | -14.798 | 0.03 | air |  |
| 19 | 5.139 | 0.18 | 1.84666 / 23.8 | element 10 |
| 20 | 2.813 | 0.92 | 1.48749 / 70.2 | element 11 |
| 21 | -10.734 | d21 | air |  |
| 22 | infinity | 0.35 | 1.51633 / 64.1 | plate |
| 23 | infinity | 0.71 | air |  |
| 24 | infinity | 0.24 | 1.55 / 60 | plate |
| 25 | infinity | 3.54 | 1.58913 / 61.2 | plate |
| 26 | infinity | 0.43 | 1.52 / 64 | plate |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 4.96776 | -4.05089E-03 | 1.76723E-04 | -1.75115E-04 | 2.10926E-05 |
| 17 | 9.0415 | -7.00032E-04 | -3.35049E-04 | 1.70823E-04 | -2.51122E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.11 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 7.19 | mm | 0.11 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 15.66 | mm | 0.11 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a shortest focal length of 1.
- Misprint corrected: the term A4 of surface 15 is printed as -4.85089e-03 and taken as
  -4.05089e-03. As printed the light on the axis is spread over 0.18 to 0.21 at the first two
  positions, with this one digit changed over 0.005. No other single change in the aspheric terms
  does nearly as well; example 7 has -4.20704e-03 here.
- The table was read by an AI from the text of the patent and traced before it was taken.
