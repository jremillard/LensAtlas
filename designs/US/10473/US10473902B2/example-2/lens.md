# Projection zoom lens, 19 elements, 7.73 to 7.79 mm, f/1.85

- lens: US10473902B2/example-2
- source: US10473902B2
- example: Example 2, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 7.73 to 7.79
- f_number: 1.85
- half_field_deg: 63.59 to 63.79
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection system and projection-type image
display apparatus". It has 19 elements with 8 aspheric surfaces. The focal length is 7.73 to 7.79 mm
at f/1.85, with a half field of 63.59 to 63.79 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | d8 | d12 | object distance |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.73 | 1.85 | 63.59 | 14.406 | 26.025 | 7.185 | 26.06 | 900 |
| 2 | 7.69 | 1.85 | 63.43 | 14.911 | 26.181 | 7.17 | 25.414 | 600 |
| 3 | 7.79 | 1.85 | 63.79 | 13.727 | 25.791 | 7.206 | 26.952 | 3000 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -87.355 | 5.486 | 1.5094 / 56.6 | asphere |
| 2 | 104.27 | d2 | air | asphere |
| 3 | 59.74 | 3.5 | 1.83481 / 42.73 |  |
| 4 | 28.143 | 15.617 | air |  |
| 5 | 68.243 | 3.37 | 1.83481 / 42.73 |  |
| 6 | 25.161 | d6 | air |  |
| 7 | -29.135 | 3.2 | 1.83481 / 42.73 |  |
| 8 | -233.337 | d8 | air |  |
| 9 | -102.244 | 11.88 | 1.85478 / 24.8 |  |
| 10 | -46.086 | 1.424 | air |  |
| 11 | 236.848 | 10.29 | 1.7725 / 49.6 |  |
| 12 | -92.54 | d12 | air |  |
| 13 | infinity | 30 | air | stop |
| 14 | 28.521 | 10.24 | 1.497 / 81.54 |  |
| 15 | -140.597 | 1.263 | air |  |
| 16 | 115.593 | 2.5 | 1.8061 / 40.73 | asphere |
| 17 | 25.36 | 2.914 | air | asphere |
| 18 | 34.448 | 24.52 | 1.437 / 95.1 |  |
| 19 | -25.276 | 1.733 | air |  |
| 20 | -26.887 | 1.7 | 1.90366 / 31.32 |  |
| 21 | 75.059 | 0.692 | air |  |
| 22 | 66.477 | 12.18 | 1.437 / 95.1 |  |
| 23 | -34.266 | 43.047 | air |  |
| 24 | 241.546 | 9.66 | 1.58573 / 59.7 | asphere |
| 25 | -75.08 | 88.696 | air | asphere |
| 26 | 223.305 | 7.64 | 1.92286 / 20.88 |  |
| 27 | -233.194 | 79.495 | air |  |
| 28 | 48.85 | 3.8 | 1.51633 / 64.06 | asphere |
| 29 | 33.713 | 44.916 | air | asphere |
| 30 | 54.381 | 8.33 | 1.43875 / 94.93 |  |
| 31 | -90.118 | 19.104 | air |  |
| 32 | 90.4 | 6 | 1.43875 / 94.93 |  |
| 33 | -70.269 | 0.542 | air |  |
| 34 | -61.383 | 1.7 | 1.72825 / 28.46 |  |
| 35 | 46.915 | 2.06 | air |  |
| 36 | 97.503 | 4.32 | 1.8061 / 40.73 |  |
| 37 | -166.039 | 52.767 | air |  |
| 38 | 138.202 | 5.44 | 1.92286 / 20.88 |  |
| 39 | -107.524 | 10 | air |  |
| 40 | infinity | 40 | 1.51633 / 64.14 | plane plate |
| 41 | infinity | 11.276 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -77.405 | 4.19385E-03 | 5.22321E-05 | 1.45076E-06 | -5.43576E-08 | 4.30781E-10 | 4.66814E-12 | -2.49723E-14 | -2.75641E-16 | -1.29778E-18 | -6.71539E-21 | 1.66091E-23 | 4.29748E-24 | 9.03939E-26 | -9.43222E-29 | 1.05074E-29 | 3.09732E-32 | 6.19218E-34 | 9.50067E-36 | 7.54473E-38 |
| 2 | 2.483 | 7.50394E-03 | 1.9526E-04 | 1.09379E-07 | -1.57442E-08 | -2.47333E-10 | -1.07173E-11 | -1.87615E-13 | -2.07013E-15 | -6.93276E-18 | 4.3203E-19 | 1.79224E-20 | 4.63223E-22 | 9.03874E-24 | 1.34181E-25 | 7.8171E-28 | -5.05347E-29 | -3.27901E-30 | 0 | 0 |
| 16 | 33.4215 | 0 | 0 | -5.49797E-06 | 0 | -7.56152E-09 | 0 | -9.56258E-12 | 0 | -2.69353E-14 | 0 | 2.41468E-17 | 0 | 1.0688E-25 | 0 | 5.37538E-22 | 0 | -5.43826E-24 | 0 | 5.14632E-27 |
| 17 | -0.0433 | 0 | 0 | 9.05772E-07 | 0 | 3.67947E-09 | 0 | -1.57208E-11 | 0 | 5.66349E-14 | 0 | 3.16674E-17 | 0 | 1.0688E-25 | 0 | 3.50779E-21 | 0 | -2.78766E-23 | 0 | 4.19364E-26 |
| 24 | 4.8438 | 0 | 0 | 1.50837E-07 | 0 | -2.01031E-09 | 0 | -4.1722E-13 | 0 | 2.54886E-16 | 0 | 9.43242E-20 | 0 | -7.35113E-23 | 0 | 6.93034E-26 | 0 | -7.48293E-29 | 0 | 0 |
| 25 | -2.5574 | 0 | 0 | 2.7507E-06 | 0 | -3.22244E-09 | 0 | 1.56878E-13 | 0 | 2.92808E-16 | 0 | -5.51063E-21 | 0 | -7.14436E-23 | 0 | 0 | 0 | 0 | 0 | 0 |
| 28 | -2.142 | 0 | 0 | 1.30789E-05 | 0 | -7.22757E-09 | 0 | 5.28697E-12 | 0 | -1.73181E-15 | 0 | 4.81888E-20 | 0 | 2.11369E-22 | 0 | -1.85194E-24 | 0 | -1.44804E-27 | 0 | 0 |
| 29 | -0.158 | 0 | 0 | 1.17925E-05 | 0 | -5.66759E-09 | 0 | 3.67992E-12 | 0 | -8.4082E-16 | 0 | 3.66834E-19 | 0 | 1.31287E-21 | 0 | 2.10745E-24 | 0 | -2.38035E-26 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.73 | mm | 0.0773 | printed | Table 5 |
| f_2 | focal length | position 2 | 7.69 | mm | 0.0769 | printed | Table 5 |
| f_3 | focal length | position 3 | 7.79 | mm | 0.0779 | printed | Table 5 |
| f_rear | focal length of surfaces 25 to the end alone, in air |  | -441.493 | mm | 1.8 | printed | text, fU2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens makes a real image of the display inside; the front lenses enlarge it. A usual sign rule
  therefore makes the focal length negative. The patent prints its absolute value.
- Surfaces 1 and 2 have even and odd terms. The table calls the term r^n the "n-th aspheric surface
  coefficient".
- The diameter of the image circle on the display is 31 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
