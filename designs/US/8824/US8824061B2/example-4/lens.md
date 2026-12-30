# Zoom lens, 12 elements, 5.15 to 24.25 mm, f/4 to 5.2

- lens: US8824061B2/example-4
- source: US8824061B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 24.25
- f_number: 4 to 5.2
- half_field_deg: 39.9 to 8.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 12
elements and 8 aspheric surfaces. The focal length is 5.15 to 24.25 mm at f/4 to 5.2, with a half
field of 39.9 to 8.6 degrees. The table gives 3 positions.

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
| 1 | 5.15 | 4 | 39.9 | 0.3 | 7.177 | 5.418 | 2.362 | 6.483 | 0.000214 |
| 2 | 11.76 | not given | not given | 3.751 | 3.726 | 2.396 | 2.487 | 9.38 | 0.000425 |
| 3 | 24.25 | 5.2 | 8.6 | 6.436 | 1.041 | 1.184 | 1.406 | 11.673 | 0.006124 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -200 | 0.7 | 1.92286 / 20.9 | element 1 |
| 2 | 16.3201 | 1.35 | air |  |
| 3 | infinity | 10.05 | 1.7859 / 44.2 |  |
| 4 | infinity | 0.04 | air |  |
| 5 | infinity | 1.52 | 1.603 / 65.4 | element 2 |
| 6 | -19.0352 | 0.1 | air |  |
| 7 | 10.0322 | 2 | 1.5917 / 60.7 | element 3, asphere |
| 8 | -32.6657 | d8 | air | asphere |
| 9 | -26.8505 | 0.58 | 1.883 / 40.8 | element 4 |
| 10 | 5.5232 | 0.7 | air |  |
| 11 | 26.9523 | 2 | 1.92286 / 20.9 | element 5 |
| 12 | -5.7048 | 0.52 | 1.883 / 40.8 | element 6 |
| 13 | 9.662 | 0.15 | air |  |
| 14 | 11.1617 | 0.87 | 1.50957 / 56.5 | element 7, asphere |
| 15 | 27.9489 | d15 | air | asphere |
| 16 | infinity | 0.6 | air | stop |
| 17 | 7.3686 | 1.2 | 1.50957 / 56.5 | element 8, asphere |
| 18 | 85.6465 | d18 | air | asphere |
| 19 | 5.1666 | 3.72 | 1.48749 / 70.2 | element 9 |
| 20 | -115.3627 | 0.55 | 2.00069 / 25.5 | element 10 |
| 21 | 6.7515 | 0.25 | air |  |
| 22 | 5.4886 | 2.04 | 1.50957 / 56.5 | element 11, asphere |
| 23 | -8.4975 | d23 | air | asphere |
| 24 | 31.4176 | 0.55 | 1.883 / 40.8 | element 12 |
| 25 | 8 | d25 | air |  |
| 26 | infinity | 0.83 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 7 | -3.32442 | 3.7877042E-04 | 6.090719E-05 | 5.3251741E-05 | 5.6832257E-06 | -1.9218208E-06 | -4.1674516E-07 | -2.2350814E-08 |
| 8 | 2.3286131 | 7.4327677E-04 | -6.3291191E-04 | 2.2611313E-04 | -1.3805425E-05 | -3.8047424E-06 | -4.7752927E-07 | 1.6443066E-08 |
| 14 | -26.5278811 | 1.2350185E-03 | 2.9115709E-04 | 3.3085945E-03 | -2.5680426E-03 | 6.205352E-04 | 3.9181008E-04 | -3.053402E-04 |
| 15 | -26.0751464 | -3.3517469E-04 | 9.858111E-04 | -3.2719417E-03 | 3.0213684E-03 | -9.0192224E-04 | -3.1429948E-04 | 1.5719458E-04 |
| 17 | -5.0322114 | 1.5545582E-04 | 1.0235952E-03 | -2.967345E-05 | 1.6033067E-05 | 2.6681513E-07 | -9.0569175E-08 | -8.4365451E-09 |
| 18 | -0.878861 | -1.8801214E-05 | -9.7302036E-05 | 1.0121496E-04 | -1.7941339E-05 | 5.1352823E-06 | 8.2895956E-07 | 7.1057149E-08 |
| 22 | -0.7712912 | 9.2915646E-04 | -3.5513275E-03 | 1.4959163E-03 | -5.3751254E-04 | 3.0070242E-05 | 1.4540848E-05 | 8.4681737E-06 |
| 23 | -3.1035648 | 1.4874373E-03 | -2.1831261E-03 | 1.805531E-03 | -4.6591447E-04 | -5.8966101E-05 | 3.3262808E-05 | 8.0836664E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 7 | 9.9958505E-09 | 3.3101195E-09 | 6.0489342E-10 | -5.7909451E-11 | -3.4864385E-11 | -6.3681432E-12 | 1.2428209E-12 |
| 8 | 2.8555688E-08 | 7.508354E-09 | 1.0292197E-09 | -1.5752334E-10 | -1.2941576E-10 | -2.9568584E-11 | 8.3084225E-12 |
| 14 | 3.5864653E-05 | 2.7335387E-05 | -7.2902038E-06 | 0 | 0 | 0 | 0 |
| 15 | 8.1535142E-05 | -5.1096412E-05 | 6.8473222E-06 | 0 | 0 | 0 | 0 |
| 17 | -3.6932459E-10 | -1.7671561E-12 | 1.2396868E-12 | 0 | 0 | 0 | 0 |
| 18 | 4.6499787E-09 | 2.5907282E-10 | 1.2907091E-11 | 0 | 0 | 0 | 0 |
| 22 | -2.598171E-06 | -1.2833413E-06 | 3.5973279E-07 | 0 | 0 | 0 | 0 |
| 23 | 1.7344766E-06 | -3.501547E-06 | 6.6836215E-07 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 11.76 | mm | 0.047 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 24.25 | mm | 0.097 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
