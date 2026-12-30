# Projection zoom lens, 21 elements, 8.05 to 8.1 mm, f/1.95

- lens: US10473902B2/example-1
- source: US10473902B2
- example: Example 1, in text.md
- type: projection lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 8.05 to 8.1
- f_number: 1.95
- half_field_deg: 68.6 to 68.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection system and projection-type image
display apparatus". It has 21 elements with 8 aspheric surfaces. The focal length is 8.05 to 8.1 mm
at f/1.95, with a half field of 68.6 to 68.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | d8 | d12 | object distance |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.05 | 1.95 | 68.6 | 10.131 | 30.753 | 6.799 | 46.498 | 900 |
| 2 | 8.01 | 1.95 | 68.46 | 10.502 | 30.906 | 6.792 | 45.981 | 600 |
| 3 | 8.1 | 1.95 | 68.9 | 9.612 | 30.521 | 6.81 | 47.238 | 3000 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -75.989 | 5.5 | 1.5094 / 56.6 | asphere |
| 2 | 112.662 | d2 | air | asphere |
| 3 | 60.275 | 3.8 | 1.83481 / 42.73 |  |
| 4 | 33.168 | 14.278 | air |  |
| 5 | 68.899 | 3.2 | 1.804 / 46.58 |  |
| 6 | 23.577 | d6 | air |  |
| 7 | -27.497 | 3.2 | 1.83481 / 42.73 |  |
| 8 | -148.796 | d8 | air |  |
| 9 | -86.903 | 14.15 | 1.8061 / 33.27 |  |
| 10 | -40.744 | 0.2 | air |  |
| 11 | 118.453 | 9.39 | 1.804 / 46.58 |  |
| 12 | -187.435 | d12 | air |  |
| 13 | 30.36 | 10.02 | 1.497 / 81.54 |  |
| 14 | -126.045 | 0.509 | air |  |
| 15 | 116.851 | 2.5 | 1.8061 / 40.73 | asphere |
| 16 | 26.764 | 3.065 | air | asphere |
| 17 | 40.741 | 21.83 | 1.437 / 95.1 |  |
| 18 | -26.136 | 0.528 | air |  |
| 19 | -29.159 | 2.87 | 1.90366 / 31.32 |  |
| 20 | 93.799 | 1.385 | air |  |
| 21 | 70.804 | 12.93 | 1.437 / 95.1 |  |
| 22 | -47.24 | 45 | air |  |
| 23 | 309.297 | 10.96 | 1.51633 / 64.06 | asphere |
| 24 | -58.426 | 84.359 | air | asphere |
| 25 | 187.026 | 12.03 | 1.92286 / 20.88 |  |
| 26 | -325.921 | 77.653 | air |  |
| 27 | 135.895 | 3.8 | 1.51633 / 64.06 | asphere |
| 28 | 61.542 | 35.945 | air | asphere |
| 29 | -566.992 | 5.79 | 1.84666 / 23.78 |  |
| 30 | -108.611 | 50.159 | air |  |
| 31 | 48.5376 | 8.76 | 1.43875 / 94.93 |  |
| 32 | -94.92 | 0.786 | air |  |
| 33 | 82.104 | 4.24 | 1.497 / 81.54 |  |
| 34 | -1661.363 | 2.376 | air |  |
| 35 | -108.16 | 1.7 | 1.80518 / 25.42 |  |
| 36 | 41.885 | 2.829 | air |  |
| 37 | 279.108 | 3.65 | 1.497 / 81.54 |  |
| 38 | -90.589 | 52.555 | air |  |
| 39 | -188.487 | 5.77 | 1.92286 / 20.82 |  |
| 40 | -60.096 | 0.2 | air |  |
| 41 | 47.639 | 4.67 | 1.62299 / 58.16 |  |
| 42 | 69.997 | 10 | air |  |
| 43 | infinity | 45 | 1.51633 / 64.14 | plane plate |
| 44 | infinity | 13.312 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -40.3041 | 1.20977E-03 | 8.08099E-05 | 1.81947E-06 | -6.08259E-08 | 3.77293E-10 | 4.46022E-12 | -2.31166E-14 | -2.40212E-16 | -1.0055E-18 | -5.42041E-21 | -4.47977E-23 | 3.29487E-24 | 6.50421E-26 | -3.50534E-28 | 1.0278E-30 | -2.69961E-32 | -2.74931E-34 | -1.01711E-35 | 3.65811E-38 |
| 2 | 3.4247 | 3.642E-03 | 1.66092E-04 | -1.87829E-07 | -7.33706E-09 | -5.8283E-11 | -7.59351E-12 | -1.48726E-13 | -2.03262E-15 | -1.78149E-17 | -1.4406E-20 | 5.19308E-21 | 1.68675E-22 | 3.45783E-24 | 4.9522E-26 | 6.63467E-28 | 7.58685E-30 | -1.85169E-32 | -5.85377E-33 | -2.02698E-34 |
| 15 | 34.5621 | 0 | 0 | -5.3928E-06 | 0 | -5.11825E-09 | 0 | -3.05157E-12 | 0 | -6.60415E-14 | 0 | 2.41466E-17 | 0 | -1.87073E-31 | 0 | 1.31825E-21 | 0 | -5.23374E-24 | 0 | 1.14118E-27 |
| 16 | -0.0931 | 0 | 0 | 2.64522E-07 | 0 | 4.20931E-09 | 0 | 2.78103E-12 | 0 | -4.8685E-14 | 0 | 3.16672E-17 | 0 | -1.86341E-31 | 0 | 4.6058E-21 | 0 | -2.32077E-23 | 0 | 2.56724E-26 |
| 23 | -62.2625 | 0 | 0 | 1.52405E-06 | 0 | -1.37179E-09 | 0 | -3.72776E-13 | 0 | 3.47591E-16 | 0 | 1.65952E-19 | 0 | -3.1262E-23 | 0 | 0 | 0 | 0 | 0 | 0 |
| 24 | -3.4895 | 0 | 0 | 3.83114E-06 | 0 | -2.54199E-09 | 0 | 1.88975E-13 | 0 | 3.03512E-16 | 0 | 7.37803E-21 | 0 | 5.47911E-23 | 0 | 0 | 0 | 0 | 0 | 0 |
| 27 | -9.7144 | 0 | 0 | 1.17568E-05 | 0 | -9.36248E-09 | 0 | 3.63538E-12 | 0 | -8.79099E-16 | 0 | 2.17155E-19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 28 | -0.0643 | 0 | 0 | 1.16727E-05 | 0 | -8.00838E-09 | 0 | 4.00574E-13 | 0 | 1.04775E-15 | 0 | 8.91214E-21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.05 | mm | 0.0805 | printed | Table 1 |
| f_2 | focal length | position 2 | 8.01 | mm | 0.0801 | printed | Table 1 |
| f_3 | focal length | position 3 | 8.1 | mm | 0.081 | printed | Table 1 |
| f_rear | focal length of surfaces 25 to the end alone, in air |  | -248.79 | mm | 1 | printed | text, fU2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not give its place for this example. Examples 2 and 4 have a stop ST1 just in
  front of the lens that is here at surface 13. With the stop there the traced picture is sharp at
  every position.
- The lens makes a real image of the display inside; the front lenses enlarge it. A usual sign rule
  therefore makes the focal length negative. The patent prints its absolute value.
- Surfaces 1 and 2 have even and odd terms. The table calls the term r^n the "n-th aspheric surface
  coefficient".
- The diameter of the image circle on the display is 37 mm.
- The table prints no glass for the prism between surfaces 43 and 44. The glass of the same prism in
  the other examples (1.51633 / 64.14) is used.
- The table prints the radius of surface 31 as 48.2376. This is a misprint for 48.5376: with it the
  focal length of the rear group is -248.80 mm (the text prints -248.79, the printed radius gives
  -248.91), the image falls at the printed distance and the lens is sharp at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
