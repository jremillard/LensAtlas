# Zoom lens, 12 elements, 5.14 to 24.22 mm, f/4.1 to 5.4

- lens: US8824061B2/example-3
- source: US8824061B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.14 to 24.22
- f_number: 4.1 to 5.4
- half_field_deg: 40 to 8.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 12
elements and 8 aspheric surfaces. The focal length is 5.14 to 24.22 mm at f/4.1 to 5.4, with a half
field of 40 to 8.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d18 | d23 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.14 | 4.1 | 40 | 0.3 | 7.338 | 5.648 | 2.93 | 6.161 | -0.00074 |
| 2 | 11.75 | not given | not given | 3.833 | 3.805 | 2.445 | 2.754 | 9.539 | 0.003015 |
| 3 | 24.22 | 5.4 | 8.7 | 6.612 | 1.025 | 1.043 | 1.419 | 12.277 | 0.007706 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -200 | 0.6 | 1.92286 / 20.9 | element 1 |
| 2 | 16.0654 | 1.33 | air |  |
| 3 | infinity | 9.95 | 1.7859 / 44.2 |  |
| 4 | infinity | 0.04 | air |  |
| 5 | infinity | 1.5 | 1.603 / 65.4 | element 2 |
| 6 | -19.863 | 0.1 | air |  |
| 7 | 9.7817 | 2 | 1.56865 / 58.6 | element 3, asphere |
| 8 | -29.1169 | d8 | air | asphere |
| 9 | -24.9813 | 0.54 | 1.883 / 40.8 | element 4 |
| 10 | 4.727 | 0.47 | air |  |
| 11 | 9.818 | 2.27 | 1.84666 / 23.8 | element 5 |
| 12 | -5.15 | 0.53 | 1.883 / 40.8 | element 6 |
| 13 | 10.3083 | 0.3 | air |  |
| 14 | -30.6477 | 0.87 | 1.50957 / 56.5 | element 7, asphere |
| 15 | -15.677 | d15 | air | asphere |
| 16 | infinity | 0.6 | air | stop |
| 17 | 7.1973 | 1.2 | 1.50957 / 56.5 | element 8, asphere |
| 18 | 66.9432 | d18 | air | asphere |
| 19 | 5.1012 | 3.05 | 1.48749 / 70.2 | element 9 |
| 20 | 57.4813 | 0.55 | 2.00069 / 25.5 | element 10 |
| 21 | 6.079 | 0.25 | air |  |
| 22 | 5.915 | 2.02 | 1.50957 / 56.5 | element 11, asphere |
| 23 | -8.3039 | d23 | air | asphere |
| 24 | 27.7933 | 0.55 | 1.883 / 40.8 | element 12 |
| 25 | 8 | d25 | air |  |
| 26 | infinity | 0.83 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 7 | -2.1272629 | 1.8745107E-04 | -5.0123984E-05 | 6.4405544E-05 | 5.9791606E-06 | -1.9751737E-06 | -4.296089E-07 | -2.4516723E-08 |
| 8 | -1.14811 | 5.0695474E-04 | -6.026798E-04 | 2.4335514E-04 | -1.7028258E-05 | -4.0478586E-06 | -4.7443653E-07 | 1.9486713E-08 |
| 14 | -27.6504362 | 1.7572809E-03 | 1.1815245E-04 | 3.6830961E-03 | -2.5480215E-03 | 6.2223403E-04 | 3.922008E-04 | -3.0528433E-04 |
| 15 | -14.2509059 | -1.1539163E-04 | 2.0196714E-03 | -3.4049277E-03 | 3.0189443E-03 | -9.0283751E-04 | -3.1471918E-04 | 1.5713172E-04 |
| 17 | -1.5905181 | 2.4218576E-04 | -1.8281464E-04 | 1.5031134E-04 | 7.4970402E-06 | 2.1506648E-06 | 1.7798298E-07 | 1.463644E-08 |
| 18 | -10.0225102 | 1.980861E-04 | -3.9506247E-04 | 3.4509416E-04 | -7.5861809E-05 | 7.9795413E-06 | 1.6268683E-06 | 1.4839442E-07 |
| 22 | 0.9594599 | 1.0475101E-03 | -4.4640163E-03 | 1.5214792E-03 | -5.5155168E-04 | 2.3519428E-05 | 1.3868629E-05 | 8.4648886E-06 |
| 23 | -2.8716757 | 1.5715338E-03 | -2.4994536E-03 | 1.8133507E-03 | -4.6367799E-04 | -5.8520647E-05 | 3.330425E-05 | 8.0860025E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 7 | 9.7462311E-09 | 3.2881291E-09 | 6.0326041E-10 | -5.8020955E-11 | -3.4870894E-11 | -6.3685481E-12 | 1.2427995E-12 |
| 8 | 2.8974456E-08 | 7.5473112E-09 | 1.0322259E-09 | -1.573176E-10 | -1.294034E-10 | -2.956787E-11 | 8.3084615E-12 |
| 14 | 3.5869779E-05 | 2.73358E-05 | -7.2901763E-06 | 0 | 0 | 0 | 0 |
| 15 | 8.1528209E-05 | -5.1096908E-05 | 6.847288E-06 | 0 | 0 | 0 | 0 |
| 17 | 1.2563042E-09 | 1.0101439E-10 | 7.4497826E-12 | 0 | 0 | 0 | 0 |
| 18 | 1.0039219E-08 | 5.7586455E-10 | 2.9510257E-11 | 0 | 0 | 0 | 0 |
| 22 | -2.600251E-06 | -1.283408E-06 | 3.5973041E-07 | 0 | 0 | 0 | 0 |
| 23 | 1.7361622E-06 | -3.5015139E-06 | 6.6836112E-07 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.14 | mm | 0.0206 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 11.75 | mm | 0.047 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 24.22 | mm | 0.0969 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
