# Zoom lens, 6 elements, 6.84 to 19.34 mm, f/3.1 to 5.4

- lens: US7492527B2/example-6
- source: US7492527B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.84 to 19.34
- f_number: 3.1 to 5.4
- half_field_deg: 29.8 to 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Three-group zoom lens and imaging device". It
has 6 elements and 4 aspheric surfaces. The focal length is 6.84 to 19.34 mm at f/3.1 to 5.4, with a
half field of 29.8 to 10.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 6.84 | 3.1 | 29.8 | 14.67 | 4.39 | 5.54 | -0.001264 |
| 2 | 11.5 | not given | not given | 6.42 | 9.87 | 4.55 | 0.014299 |
| 3 | 19.34 | 5.4 | 10.8 | 1.18 | 17.4 | 3.96 | 0.020853 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 190.6406 | 0.6 | 1.72916 / 54.7 | element 1 |
| 2 | 6.4768 | 2.3 | air |  |
| 3 | 17.138 | 1.8 | 1.60595 / 27 | element 2, asphere |
| 4 | -468.955 | d4 | air | asphere |
| 5 | infinity | 0.75 | air | stop |
| 6 | 5.5925 | 3.52 | 1.755 / 52.3 | element 3 |
| 7 | -6.9178 | 0.66 | 1.6727 / 32.1 | element 4 |
| 8 | 6.179 | 0.2 | air |  |
| 9 | 5.8102 | 0.95 | 1.50957 / 56.5 | element 5, asphere |
| 10 | 6.7488 | d10 | air | asphere |
| 11 | 59.7154 | 1.66 | 1.50957 / 56.5 | element 6 |
| 12 | -20.1377 | d12 | air |  |
| 13 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | -0.1203895 | -8.4272221E-04 | 1.663646E-03 | -1.2361451E-03 | 4.9995601E-04 | -8.4437325E-05 | -1.5335565E-07 | 9.2552379E-07 | 1.4639216E-07 |
| 4 | -1.0136145 | -1.3852223E-03 | 2.325889E-03 | -2.2180528E-03 | 1.0189926E-03 | -2.4297693E-04 | 1.8994798E-05 | 2.1106089E-06 | -1.378388E-07 |
| 9 | -1.0113311 | -2.6835406E-03 | 1.9301562E-03 | -1.2220252E-03 | -9.1894272E-05 | -1.2324106E-05 | -9.3557688E-08 | -5.2108175E-09 | -2.7919542E-11 |
| 10 | 3.1747806 | -2.4301499E-03 | 3.1374254E-03 | -1.3514997E-03 | -2.8295996E-05 | -1.9371384E-06 | -7.0336493E-09 | -1.3662537E-10 | 1.245968E-12 |

| surface | A11 | A12 | A13 | A14 |
|---|---|---|---|---|
| 3 | -1.5183261E-08 | -2.4340824E-09 | -7.807121E-12 | -1.6427577E-12 |
| 4 | -5.9916673E-08 | 4.0648415E-09 | 6.9331766E-11 | 1.0051424E-11 |
| 9 | -1.2530334E-12 | -9.1359365E-15 | 0 | 0 |
| 10 | -3.825542E-16 | 2.3902578E-15 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.84 | mm | 0.0274 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 19.34 | mm | 0.0774 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Conics: the patent calls KA an eccentricity and does not say its equation in the text. K = KA - 1,
  because examples 1, 3 and 7 are sharp with it and not otherwise.
- With the printed numbers this example is not quite sharp at the long focal length (the rim of the
  beam crosses the axis 1 mm in front of the focus). Probably an aspheric number is misprinted. It
  was not found.
