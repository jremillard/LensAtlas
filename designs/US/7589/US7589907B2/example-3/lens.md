# Zoom lens, 7 elements, 4.25 to 11.68 mm, f/3.65 to 6.19

- lens: US7589907B2/example-3
- source: US7589907B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.25 to 11.68
- f_number: 3.65 to 6.19
- half_field_deg: 39.16 to 19.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens system, image pickup device and
digital device". It has 7 elements and 9 aspheric surfaces. The focal length is 4.25 to 11.68 mm at
f/3.65 to 6.19, with a half field of 39.16 to 19.58 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.25 | 3.65 | 39.165 | 3.541 | 3.079 | 0.3 | 0.499518 |
| 2 | 7.43 | 4.88 | 39.165 | 3.208 | 0.872 | 2.84 | 0.497091 |
| 3 | 11.68 | 6.19 | 19.5825 | 1.003 | 0.3 | 5.617 | 0.494871 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.022 | 0.6 | 1.7725 / 49.36 | element 1 |
| 2 | 5.166 | d2 | air | asphere |
| 3 | 5.362 | 0.577 | 1.85135 / 40.1 | element 2, asphere |
| 4 | 2.885 | 0.1 | air | asphere |
| 5 | 4.286 | 1.022 | 1.94595 / 17.98 | element 3 |
| 6 | 5.156 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 2.305 | 1.729 | 1.66547 / 55.2 | element 4, asphere |
| 9 | -14.982 | 0.532 | air | asphere |
| 10 | 21.491 | 0.4 | 1.92286 / 20.88 | element 5 |
| 11 | 4.186 | 2.783 | air |  |
| 12 | 11.888 | 1.114 | 1.80486 / 24.74 | element 6, asphere |
| 13 | 65.209 | d13 | air | asphere |
| 14 | 11.611 | 0.7 | 1.6028 / 28.3 | element 7, asphere |
| 15 | 11.507 | 0.323 | air | asphere |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.0133 | -1.2798913E-03 | -7.5209648E-05 | 2.4254458E-07 | 0 | 0 | 0 |
| 3 | 0 | -3.4356379E-02 | 2.2880738E-03 | 1.2895678E-04 | -1.3520398E-05 | 0 | 0 |
| 4 | 0 | -4.3903874E-02 | 5.4327089E-03 | -4.6233961E-04 | 2.9832492E-05 | 0 | 0 |
| 8 | 0 | 1.6219018E-03 | 8.8195398E-04 | 1.1595472E-03 | -3.4777101E-04 | 5.4633427E-05 | -1.0540766E-09 |
| 9 | 0 | 2.5566404E-02 | 1.0175963E-02 | -2.7771762E-03 | 3.2488816E-03 | 2.5040585E-13 | -4.2149118E-15 |
| 12 | 0 | -6.902748E-03 | 3.256324E-04 | 1.5715609E-05 | -1.2079017E-05 | -2.1238401E-08 | 0 |
| 13 | 0 | -9.0047801E-03 | 4.5663126E-04 | -3.9476184E-05 | -8.3190524E-07 | -2.4490316E-07 | 0 |
| 14 | 0 | 1.9032711E-03 | -2.3941253E-03 | 1.1284297E-04 | 0 | 0 | 0 |
| 15 | 0 | 1.1502774E-02 | -3.0580723E-03 | 1.7547531E-04 | -3.167662E-06 | 4.3843534E-08 | -1.6249613E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.25 | mm | 0.017 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.165 deg, position 1 | 3.6 | mm | 0.072 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 7.43 | mm | 0.0297 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 11.68 | mm | 0.0467 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
