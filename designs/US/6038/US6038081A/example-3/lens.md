# Video camera zoom lens, 11 elements, 4.59 to 52.92 mm, f/1.66 to 2.95

- lens: US6038081A/example-3
- source: US6038081A
- example: Example 3 in text.md
- type: video camera zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.59 to 52.92
- f_number: 1.66 to 2.95
- half_field_deg: 27.9 to 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens of four groups for a video camera, 12 times, with 5 plastic lenses and 6 aspheric
surfaces. The first lens, the biggest one, is plastic too, which makes the zoom light. By Konica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.59 | 1.66 | 27.9 | 0.55 | 19.72 | 7.89 | 7.63 | 2.007192 |
| 2 | 16.09 | not given | not given | 11.86 | 8.41 | 3.28 | 12.24 | 2.009091 |
| 3 | 52.92 | 2.95 | 2.5 | 18.55 | 1.72 | 5.68 | 9.84 | 1.961181 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.127 | 5.2 | 1.5247 / 56 | element 1, asphere |
| 2 | -29.046 | 1.42 | 1.583 / 30 | element 2 |
| 3 | 79.642 | 0.19 | air | asphere |
| 4 | 21.656 | 3.31 | 1.58913 / 61.2 | element 3 |
| 5 | -65.096 | d5 | air |  |
| 6 | 29.255 | 0.55 | 1.7725 / 49.6 | element 4 |
| 7 | 4.712 | 2.7 | air |  |
| 8 | -7.285 | 0.55 | 1.58144 / 40.7 | element 5 |
| 9 | 7.285 | 2.3 | 1.84666 / 23.8 | element 6 |
| 10 | -130.838 | d10 | air |  |
| 11 | 15.517 | 2.55 | 1.497 / 56 | element 7, asphere |
| 12 | -36.276 | d12 | air | asphere |
| 13 | 17.295 | 3.2 | 1.497 / 56 | element 8, asphere |
| 14 | -14 | 1.5 | 1.583 / 30 | element 9 |
| 15 | 9.694 | 0.35 | air | asphere |
| 16 | 12.558 | 4.1 | 1.58913 / 61.2 | element 10 |
| 17 | -12.558 | d17 | air |  |
| 18 | infinity | 4.48 | 1.51633 / 64.1 | element 11 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|
| 1 | 9.9609 | 0 | -1.30064E-05 | 5.00198E-08 | 7.7081E-11 | -1.82634E-12 | 7.25944E-16 |
| 3 | 31.779 | 0 | -1.31921E-06 | 6.63602E-08 | 1.21266E-10 | -2.9556E-12 | 1.70625E-15 |
| 11 | 0.97712 | 0 | -4.7396E-04 | 4.2519E-05 | -2.2661E-06 | 5.9082E-08 | -6.0903E-10 |
| 12 | -0.36278 | 6.4379E-06 | -4.2064E-04 | 4.865E-05 | -2.4674E-06 | 6.16579E-08 | -6.1496E-10 |
| 13 | 1.9258 | 0 | -3.6906E-04 | 3.3913E-05 | -2.0793E-06 | 5.4339E-08 | -5.6412E-10 |
| 15 | -1.3958 | 0 | 9.1914E-05 | 2.8443E-05 | -2.1473E-06 | 6.6675E-08 | -8.0236E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.59 | mm | 0.02 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 16.09 | mm | 0.02 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 52.92 | mm | 0.02 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The fourth term of surface 11 is printed as a second A8. It is A10, as in the other examples.
- The place of the stop is not printed. Surface 11, the front of the third group, is a usual place.
- 5 of the lenses are made of plastic (marked * in the table).
- The table was read by an AI from the text of the patent and traced before it was taken.
