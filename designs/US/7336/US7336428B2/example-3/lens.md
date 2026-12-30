# Zoom lens, 8 elements, 3.995 to 17.995 mm, f/2.77 to 4.83

- lens: US7336428B2/example-3
- source: US7336428B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.995 to 17.995
- f_number: 2.77 to 4.83
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 8 elements and 5 aspheric surfaces. The focal length is 3.995 to
17.995 mm at f/2.77 to 4.83. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 3.995 | 2.77 | not given | 27.65 | 3.8 | 4.77 |
| 2 | 8.55 | 3.36 | not given | 10.79 | 13.22 | 3.08 |
| 3 | 17.995 | 4.83 | not given | 2.05 | 27.89 | 1.86 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4500.383 | 1.32 | 1.7725 / 49.6 | element 1 |
| 2 | 9.359 | 2.41 | air |  |
| 3 | 24.524 | 1.39 | 1.7433 / 49.33 | element 2, asphere |
| 4 | 8.963 | 2.41 | air | asphere |
| 5 | 17.943 | 2.89 | 1.84666 / 23.78 | element 3 |
| 6 | 284.297 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 19.436 | 1.53 | 1.7433 / 49.33 | element 4, asphere |
| 9 | 137.997 | 0.18 | air |  |
| 10 | 11.381 | 3.19 | 1.7725 / 49.6 | element 5 |
| 11 | 4390.531 | 3.25 | 1.84666 / 23.78 | element 6 |
| 12 | 8.26 | 0.69 | air |  |
| 13 | 26.872 | 2.09 | 1.48749 / 70.23 | element 7 |
| 14 | -12.935 | d14 | air |  |
| 15 | 24.5 | 1.9 | 1.497 / 81.54 | element 8, asphere |
| 16 | -24.796 | d16 | air | asphere |
| 17 | infinity | 0.76 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.44 | air |  |
| 19 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.09346E-22 | 7.42289E-06 | -8.34361E-08 | 2.82193E-10 |
| 4 | -0.145 | -2.76977E-04 | 8.02851E-06 | -1.22644E-07 | -8.03256E-13 |
| 8 | -4.326 | 3.58731E-06 | 1.37882E-06 | -1.1829E-07 | 3.5721E-09 |
| 15 | 27.818 | -5.163E-04 | -6.6341E-07 | -1.73194E-06 | -5.52968E-10 |
| 16 | 0 | -2.87839E-04 | 4.8582E-05 | -5.3416E-06 | 1.27186E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.995 | mm | 0.016 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 8.55 | mm | 0.0342 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 17.995 | mm | 0.072 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
