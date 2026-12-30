# Zoom lens, 7 elements, 6.67 to 18.85 mm, f/4.53 to 5.1

- lens: US7180684B1/embodiment-2
- source: US7180684B1
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.67 to 18.85
- f_number: 4.53 to 5.1
- half_field_deg: 30.2 to 10.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom optical system". It has 7 elements and 6
aspheric surfaces. The focal length is 6.67 to 18.85 mm at f/4.53 to 5.1, with a half field of 30.2
to 10.7 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.67 | 4.53 | 30.2 | 0.35 | 15.4 | 12.45 | -0.002063 |
| 2 | 18.85 | 5.1 | 10.7 | 10.26 | 3.3 | 14.64 | 0.000065 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.7061 | 0.75 | 1.80518 / 25.4 | element 1 |
| 2 | 11.0003 | 2.73 | air |  |
| 3 | infinity | 8.9 | 1.7859 / 44.2 |  |
| 4 | infinity | 0.05 | air |  |
| 5 | 15.5556 | 2.51 | 1.58809 / 60.4 | element 2, asphere |
| 6 | -17.4293 | d6 | air | asphere |
| 7 | -20.0619 | 0.8 | 1.80348 / 40.4 | element 3, asphere |
| 8 | 6.2807 | 1.06 | air | asphere |
| 9 | 9.0982 | 1.7 | 1.92286 / 18.9 | element 4 |
| 10 | 25.2351 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 5.804 | 3.71 | 1.84666 / 23.8 | element 5 |
| 13 | -5.804 | 0.8 | 1.92286 / 18.9 | element 6 |
| 14 | 4.9013 | 0.2 | air |  |
| 15 | 5.451 | 2.3 | 1.51007 / 56.2 | element 7, asphere |
| 16 | -29.9187 | d16 | air | asphere |
| 17 | infinity | 0.85 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0.4912069 | 3.9208178E-05 | 2.7667705E-05 | -4.9563963E-05 | 7.1616506E-06 | -8.0528622E-07 | 3.0010886E-08 | 1.4064101E-08 |
| 6 | -5.5561462 | 1.6307361E-04 | -9.991095E-05 | -1.6903019E-05 | -8.0880629E-07 | 2.2953182E-07 | 1.3608465E-07 | -4.7668751E-09 |
| 7 | -98.5840668 | 8.5228393E-04 | -1.2350851E-03 | 1.3308189E-04 | -1.8120603E-05 | 7.2991718E-06 | 3.7584936E-07 | -3.3012359E-07 |
| 8 | 0.4976842 | 4.5258735E-04 | 5.1896427E-04 | -5.575468E-04 | 5.0146003E-05 | -5.2337496E-06 | 3.7703741E-06 | -2.6762316E-07 |
| 15 | 4.0948807 | -5.9417278E-04 | -1.6108152E-03 | -2.9546806E-03 | 1.0591787E-03 | 8.2889684E-05 | -1.5877049E-04 | -8.6534314E-05 |
| 16 | -10.9915499 | -2.1756999E-04 | 1.3341972E-03 | 6.7729418E-05 | -3.5289965E-04 | 8.2617933E-05 | 8.9294154E-05 | 8.4040112E-06 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 5 | 2.2801412E-10 | -1.3713204E-10 | -8.6099389E-11 |
| 6 | -2.4602899E-09 | -2.9444038E-10 | 4.8229839E-12 |
| 7 | 2.3419032E-08 | 0 | 0 |
| 8 | -9.0003768E-08 | 0 | 0 |
| 15 | -8.2764803E-06 | 4.9781809E-05 | -1.5962419E-05 |
| 16 | -2.1462606E-05 | -6.5522234E-06 | 3.7610168E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.67 | mm | 0.0267 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 18.85 | mm | 0.0754 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
