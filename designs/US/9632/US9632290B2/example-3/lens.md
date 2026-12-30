# Wide-angle lens, 10 elements, 1.308 mm, f/1.98

- lens: US9632290B2/example-3
- source: US9632290B2
- example: Example 3, in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.308
- f_number: 1.98
- half_field_deg: 94
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent
"Wide-angle lens system and imaging apparatus". It has 10 elements and 4 aspheric surfaces. The
focal length is 1.308 mm at f/1.98, with a half field of 94 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7765 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 94.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.8119 | 1.4 | 1.91082 / 35.2 | element 1 |
| 2 | 9.9492 | 2.016 | air |  |
| 3 | 8.5911 | 2.0666 | 1.5441 / 56.1 | element 2, asphere |
| 4 | 2.4445 | 4.4261 | air | asphere |
| 5 | 5.702 | 1.3 | 1.5441 / 56.1 | element 3, asphere |
| 6 | 1.8005 | 1.6351 | air | asphere |
| 7 | 14.3555 | 1.1967 | 1.94595 / 18 | element 4 |
| 8 | -9.6706 | 1.553 | air |  |
| 9 | infinity | 0.459 | air |  |
| 10 | 21.1574 | 1.5 | 1.94595 / 18 | element 5 |
| 11 | 4.0009 | 0.01 | 1.56732 / 42.8 | element 6 |
| 12 | 4.0009 | 1.3318 | 1.713 / 53.9 | element 7 |
| 13 | -5.5816 | 0.3526 | air |  |
| 14 | 9.9063 | 0.8 | 1.94595 / 18 | element 8 |
| 15 | 5.6086 | 0.2982 | air |  |
| 16 | 6.4876 | 1.544 | 1.59282 / 68.6 | element 9 |
| 17 | -12.9374 | 0.3099 | air |  |
| 18 | 5.9789 | 1.5042 | 1.59282 / 68.6 | element 10 |
| 19 | 127.9672 | 1.947 | air |  |
| 20 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.010013 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -1.13272 | 1.28145E-03 | -4.94678E-05 | 6.60284E-07 | -2.97937E-09 | 0 |
| 4 | -0.82362 | 3.81367E-03 | 1.82307E-04 | 1.31899E-08 | -1.24802E-06 | 0 |
| 5 | -10 | -5.03432E-03 | -5.61504E-06 | 8.77802E-06 | 1.89102E-07 | -2.18462E-08 |
| 6 | -1.07822 | -8.2511E-03 | 2.82644E-04 | 1.12986E-04 | -6.32666E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.3077 | mm | 0.006 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
