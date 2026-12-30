# Zoom lens, 15 elements, 1 to 33.723 mm, f/2.88 to 4.99

- lens: US8228620B2/example-1
- source: US8228620B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 1 to 33.723
- f_number: 2.88 to 4.99
- half_field_deg: 43.28 to 1.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Variable focal length lens system and image pickup
device". It has 15 elements and 5 aspheric surfaces. The focal length is 1 to 33.723 mm at f/2.88 to
4.99, with a half field of 43.28 to 1.35 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d19 | d25 | d28 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.88 | 43.28 | 0.169 | 10.213 | 0.338 | 2.059 | 2.302 | 0.16009 |
| 2 | 2.284 | 3.55 | 19.525 | 2.672 | 5.87 | 2 | 1.985 | 2.376 | 0.159583 |
| 3 | 7.377 | 4 | 6.245 | 7.167 | 2.777 | 3.588 | 1.068 | 3.206 | 0.159463 |
| 4 | 15.277 | 4.16 | 3.035 | 8.93 | 1.272 | 4.129 | 0.793 | 3.481 | 0.158226 |
| 5 | 33.723 | 4.99 | 1.355 | 10.062 | 0.237 | 4.13 | 2.843 | 1.431 | 0.155477 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.0711 | 0.316 | 1.91082 / 35.26 | element 1 |
| 2 | 9.6397 | 1.179 | 1.497 / 81.6 | element 2 |
| 3 | -170.2927 | 0.023 | air |  |
| 4 | 10.0481 | 0.654 | 1.603 / 65.5 | element 3 |
| 5 | 32.5872 | 0.023 | air |  |
| 6 | 14.0309 | 0.528 | 1.603 / 65.5 | element 4 |
| 7 | 54.3531 | d7 | air |  |
| 8 | infinity | 0.226 | 1.88072 / 37.3 | element 5, asphere |
| 9 | 2.2079 | 1.076 | air | asphere |
| 10 | -6.6061 | 0.135 | 1.84548 / 43.2 | element 6 |
| 11 | 5.6597 | 0.023 | air |  |
| 12 | 4.5669 | 0.564 | 1.94595 / 17.98 | element 7 |
| 13 | -69.9367 | d13 | air | asphere |
| 14 | infinity | 0.248 | air | stop |
| 15 | 2.318 | 0.808 | 1.76802 / 50.33 | element 8, asphere |
| 16 | 41.2872 | 0.135 | 1.79978 / 29.86 | element 9 |
| 17 | 2.2033 | 0.124 | air |  |
| 18 | 6.3185 | 0.226 | 1.77263 / 49.61 | element 10 |
| 19 | -7.5875 | d19 | air |  |
| 20 | -3.3829 | 0.135 | 1.75119 / 30 | element 11 |
| 21 | 45.2652 | 0.048 | air |  |
| 22 | 4.2865 | 0.394 | 1.8039 / 25.5 | element 12 |
| 23 | -4.5371 | 0.147 | air | asphere |
| 24 | 15.1649 | 0.113 | 1.8055 / 28.97 | element 13 |
| 25 | 2.8191 | d25 | air |  |
| 26 | 3.5641 | 0.632 | 1.59535 / 66.32 | element 14 |
| 27 | -2.5023 | 0.124 | 1.80258 / 28.25 | element 15 |
| 28 | -6.3517 | d28 | air |  |
| 29 | infinity | 0.097 | 1.5168 / 64.2 |  |
| 30 | infinity | 0.226 | 1.5544 / 63.41 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 5.81241E-03 | -1.80639E-03 | 2.3425E-04 | -1.18301E-05 |
| 9 | 0 | 7.39965E-03 | -4.11593E-05 | -1.16228E-05 | -7.84965E-05 |
| 13 | 0 | -1.75118E-03 | -2.17517E-04 | 7.22426E-05 | 0 |
| 15 | 0.589204 | -9.95337E-03 | -1.85934E-03 | -9.91149E-05 | -2.70293E-04 |
| 23 | 0 | 5.08026E-03 | 8.62361E-05 | -3.79216E-04 | 2.53729E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.159 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 2.284 | mm | 0.00914 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 7.377 | mm | 0.0295 | printed | lens table of Example 1 in text.md |
| f_4 | focal length | position 4 | 15.277 | mm | 0.0611 | printed | lens table of Example 1 in text.md |
| f_5 | focal length | position 5 | 33.723 | mm | 0.135 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
