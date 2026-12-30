# Zoom lens, 5 elements, 6.91068 to 13.7493 mm, f/3.8 to 4.7

- lens: US6124987A/table-4
- source: US6124987A
- example: Example 2, table 4
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 6.91068 to 13.7493
- f_number: 3.8 to 4.7
- half_field_deg: 30.1 to 16.2
- wavelength_um: 0.5876
- reading: AI

## Description

A short zoom lens for a small image sensor, by Fuji, with 3 aspheric surfaces. A negative group in
front and a positive group behind move for zooming; the last lens alone moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | focal length | F-number | half field (deg) | d4 | d9 | d11 | bf |
|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 6.91068 | 3.8 | 30.1 | 16.10659 | 6.45415 | 0.97467 | 0.964013 |
| 2 | infinity | not given | not given | not given | 6.38314 | 6.45415 | 3.11298 | 0.960745 |
| 3 | infinity | 13.7493 | 4.7 | 16.2 | 1.54433 | 6.45415 | 5.23011 | 0.955707 |
| 4 | 500 | not given | not given | not given | 16.10659 | 6.14064 | 1.28558 | 0.964355 |
| 5 | 500 | not given | not given | not given | 6.38314 | 5.95247 | 3.61017 | 0.961598 |
| 6 | 500 | not given | not given | not given | 1.54433 | 5.74784 | 5.93037 | 0.957125 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.92282 | 0.8 | 1.806104 / 40.73 | element 1, asphere |
| 2 | 5.91626 | 3.106986 | air |  |
| 3 | 7.50599 | 1.885743 | 1.803701 / 25.12 | element 2 |
| 4 | 9.58776 | d4 | air |  |
| 5 | infinity | 1.92092 | air | stop |
| 6 | 4.47326 | 2.302781 | 1.766277 / 48.35 | element 3 |
| 7 | -23.9138 | 0.391185 | air |  |
| 8 | -37.05972 | 0.8 | 1.80645 / 24.4 | element 4, asphere |
| 9 | 5.37284 | d9 | air | asphere |
| 10 | 19.87692 | 1.598789 | 1.5491 / 51.1 | element 5 |
| 11 | -78.0983 | d11 | air |  |
| 12 | infinity | 2.9 | 1.5168 / 64.17 | glass plate |
| 13 | infinity | bf | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.062688 | 1.05326E-04 | 8.5942E-08 | 2.45358E-08 |
| 8 | 0.002297 | -7.39471E-04 | -5.26376E-05 | -7.57457E-07 |
| 9 | 0.005156 | 3.03835E-03 | 1.34683E-04 | 2.61054E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.91068 | mm | 0.0276427316 | printed | text of example 2 |
| f_3 | focal length | position 3 | 13.7493 | mm | 0.0549971201 | printed | text of example 2 |
| f_g1 | focal length, front group, surfaces 1 to 4 |  | -18.032 | mm | 0.1442556808 | printed | text of example 2 |
| f_g2 | focal length, rear group, surfaces 5 to 11, position 1 | position 1 | 11.2207 | mm | 0.0897656142 | printed | text of example 2 |
| f_e5 | focal length, element 5, surfaces 10 to 11 |  | 28.8891 | mm | 0.2311124105 | printed | text of example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The formula of the aspheres is printed with 1 - K. In table 1 the numbers only bring the rays
  together as 1 + K, the usual form: K is taken as printed.
- Positions 1 to 3 are for an object at infinity, positions 4 to 6 for an object 500 mm from the
  lens (table 6). The patent prints no focal length for the middle position.
- The focal length of the last lens comes out 0.5 % longer than printed; the other focal lengths
  agree better.
- The table was read by an AI from the text of the patent and traced before it was taken.
