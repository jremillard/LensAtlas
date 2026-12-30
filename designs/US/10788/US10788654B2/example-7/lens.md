# Projection zoom lens with an image inside, 23 elements, 1 to 1.6 mm, f/2 to 2.31

- lens: US10788654B2/example-7
- source: US10788654B2
- example: Example 7, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.6
- f_number: 2 to 2.31
- half_field_deg: 65.4 to 54
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 23 elements with 4 aspheric surfaces. The
focal length is 1 to 1.6 mm at f/2 to 2.31, with a half field of 65.4 to 54 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 35.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d18 | d22 | d29 | d31 | d41 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 65.4 | 2.73 | 5.53 | 7.21 | 0.95 | 1.21 | 116.0142 |
| 2 | 1.33 | 2.18 | 58.7 | 3.07 | 5.93 | 3.84 | 1.54 | 3.25 | 116.0142 |
| 3 | 1.6 | 2.31 | 54 | 3.17 | 6.46 | 1.35 | 1.86 | 4.78 | 116.0142 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.6587 | 0.7462 | 1.53158 / 55.08 | asphere |
| 2 | -4.7136 | 0.5659 | air | asphere |
| 3 | 7.4194 | 0.5499 | 1.5168 / 64.20 |  |
| 4 | 3.3194 | 1.1485 | air |  |
| 5 | 9.3948 | 0.2546 | 1.5168 / 64.20 |  |
| 6 | 1.9682 | 2.4689 | air |  |
| 7 | -2.0853 | 0.5206 | 1.72916 / 54.68 |  |
| 8 | -2.4975 | 0.0377 | air |  |
| 9 | 176.4636 | 2.2635 | 1.80809 / 22.76 |  |
| 10 | -4.6868 | 0.4548 | air |  |
| 11 | 8.4248 | 1.4679 | 1.43875 / 94.66 |  |
| 12 | -3.7853 | 0.2074 | 1.84666 / 23.78 |  |
| 13 | -5.4932 | 0.0376 | air |  |
| 14 | -29.6049 | 0.2075 | 1.84666 / 23.78 |  |
| 15 | 3.8537 | 1.9954 | 1.497 / 81.61 |  |
| 16 | -6.4804 | 0.0377 | air |  |
| 17 | -22.4475 | 0.6364 | 1.51007 / 56.24 | asphere |
| 18 | -8.8977 | d18 | air | asphere |
| 19 | 7.1981 | 2.0199 | 1.72916 / 54.68 |  |
| 20 | -22.1354 | 0.7308 | air |  |
| 21 | -8.4758 | 0.2263 | 1.62299 / 58.16 |  |
| 22 | -34.1752 | d22 | air |  |
| 23 | -9.5394 | 0.283 | 1.5168 / 64.20 |  |
| 24 | 11.5832 | 0.655 | air |  |
| 25 | 50.478 | 1.9884 | 1.80518 / 25.42 |  |
| 26 | -8.4979 | 0.0378 | air |  |
| 27 | 6.8345 | 2.6801 | 1.8061 / 40.93 |  |
| 28 | -8.9039 | 0.4124 | 1.72825 / 28.46 |  |
| 29 | 5.3956 | d29 | air |  |
| 30 | 12.0487 | 0.6586 | 1.83481 / 42.72 |  |
| 31 | -28.1445 | d31 | air |  |
| 32 | 3.9676 | 0.7343 | 1.7725 / 49.60 |  |
| 33 | 52.2513 | 0.1903 | 1.60342 / 38.03 |  |
| 34 | 2.6537 | 0.5988 | air |  |
| 35 | infinity | 1.4811 | air | stop |
| 36 | -3.0264 | 0.1886 | 1.85478 / 24.80 |  |
| 37 | -83.2438 | 0.0378 | air |  |
| 38 | 87.646 | 0.8872 | 1.53775 / 74.70 |  |
| 39 | -3.3621 | 1.2437 | air |  |
| 40 | 16.5131 | 1.0194 | 1.43875 / 94.66 |  |
| 41 | -6.2547 | d41 | air |  |
| 42 | 8.9898 | 0.8252 | 1.80809 / 22.76 |  |
| 43 | -166.2262 | 1.8864 | air |  |
| 44 | infinity | 4.716 | 1.51633 / 64.14 | plane plate |
| 45 | infinity | 0.0943 | air |  |
| 46 | infinity | 0.5659 | 1.48749 / 70.24 | plane plate |
| 47 | infinity | 0.028 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.86225086 | -2.124410000509E-02 | 8.764219871997E-02 | -2.96181933908E-02 | -3.16251899921E-03 | 3.889121053843E-03 | -4.100149445724E-04 | -2.356125841238E-04 | 5.931901072922E-05 | 5.062111469547E-06 | -3.104882722377E-06 | 1.194071892928E-07 | 7.848426453737E-08 | -8.708704494185E-09 | -8.242371039062E-10 | 1.721842289987E-10 | -1.069754328649E-12 | -1.192856240471E-12 | 5.996030066454E-14 |
| 2 | -0.545769813 | -1.131911451977E-02 | 5.232391445587E-02 | -3.394137518277E-03 | -9.847450744338E-03 | 2.398248157358E-03 | 5.60867855731E-04 | -2.082604470428E-04 | -2.651170150092E-05 | 1.286670079869E-05 | 5.746901665485E-07 | -4.792073465961E-07 | -5.243381607092E-09 | 1.261389736187E-08 | -3.353342052583E-10 | -1.828152656482E-10 | 9.301290007919E-12 | 1.262525129507E-12 | -9.242071577295E-14 |
| 17 | 0 | 4.86544984503E-03 | -1.789268494798E-03 | 8.770735093505E-03 | -4.518130786907E-03 | 2.953875441579E-03 | -1.463979339708E-03 | -1.373699993943E-03 | 1.596739732286E-03 | -1.249106295801E-05 | -4.924127713612E-04 | 1.232157189095E-04 | 6.069362516088E-05 | -2.679620837074E-05 | -2.136206996726E-06 | 2.289940000656E-06 | -1.424848015339E-07 | -7.114255618001E-08 | 9.541825607264E-09 |
| 18 | 0 | 3.048546422776E-03 | 7.577862270575E-03 | -2.336402318057E-03 | 3.298375264222E-03 | 3.02832455344E-03 | -5.018921954912E-03 | 5.135977479058E-04 | 1.751173796111E-03 | -5.432702545374E-04 | -3.208259897434E-04 | 1.573663159033E-04 | 2.539930047512E-05 | -2.194164172319E-05 | 2.553746358019E-07 | 1.480944987261E-06 | -1.496379132831E-07 | -3.871518264486E-08 | 5.957421151799E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 25 |
| f_2 | focal length | position 2 | 1.33 | mm | 0.00532 | printed | Table 25 |
| f_3 | focal length | position 3 | 1.6 | mm | 0.0064 | printed | Table 25 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
