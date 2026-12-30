# Zoom lens, 11 elements, 4.56 to 113.66 mm, f/2.67 to 7.08

- lens: US9088724B2/example-6
- source: US9088724B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.56 to 113.66
- f_number: 2.67 to 7.08
- half_field_deg: 40.905 to 1.975
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 7 aspheric surfaces. The focal length is 4.56 to 113.66 mm at f/2.67
to 7.08, with a half field of 40.905 to 1.975 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.56 | 2.67 | 40.905 | 0.27 | 22.18 | 2.12 | 2.12 | 6.46 |
| 2 | 21.8 | 4.43 | 9.725 | 11.78 | 7.83 | 10.42 | 4.86 | 4.21 |
| 3 | 113.66 | 7.08 | 1.975 | 21.3 | 0.1 | 12.61 | 12.57 | 0.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 23.15 | 0.8 | 1.8081 / 22.76 | element 1 |
| 3 | 17.932 | 0.1 | air |  |
| 4 | 14.372 | 4.1 | 1.497 / 81.54 | element 2, asphere |
| 5 | -139.631 | d5 | air | asphere |
| 6 | -1627.983 | 0.39 | 1.883 / 40.8 | element 3 |
| 7 | 6.623 | 3.03 | air |  |
| 8 | -15.325 | 0.4 | 1.7432 / 49.29 | element 4, asphere |
| 9 | 18.414 | 0.09 | air |  |
| 10 | 15.353 | 1.9 | 1.94595 / 17.98 | element 5 |
| 11 | -91.081 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 6.731 | 2.3 | 1.59201 / 67.02 | element 6, asphere |
| 14 | -26.537 | 0.1 | air | asphere |
| 15 | 7.961 | 1.94 | 1.57135 / 52.95 | element 7 |
| 16 | -14.641 | 0.3 | 1.91082 / 35.25 | element 8 |
| 17 | 5.518 | 0.53 | air |  |
| 18 | 12.864 | 1.4 | 1.5311 / 55.91 | element 9 |
| 19 | -20.728 | d19 | air |  |
| 20 | -12.751 | 0.35 | 1.5311 / 55.91 | element 10 |
| 21 | 25.974 | d21 | air |  |
| 22 | -422.12 | 2.31 | 1.5311 / 55.91 | element 11, asphere |
| 23 | -7.273 | d23 | air | asphere |
| 24 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.4 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -2.08123E-05 | -3.05414E-08 | 0 |
| 5 | 0 | -2.31823E-06 | 8.57958E-08 | 0 |
| 8 | 0 | 9.29998E-05 | 1.48758E-06 | 0 |
| 13 | 0 | -1.95212E-04 | -3.30607E-06 | 6.34341E-08 |
| 14 | 0 | 1.24066E-04 | -2.21634E-06 | 1.70957E-07 |
| 22 | 0 | -4.38005E-04 | 1.28908E-05 | 0 |
| 23 | 0 | 1.62365E-04 | 1.53461E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.56 | mm | 0.0182 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 21.8 | mm | 0.0872 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 113.66 | mm | 0.455 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 113.05). The
  patent means something else, or the number was misread.
- Radius 11 is printed as -91.881. With it the image moves by 0.19 mm between the positions and the
  focal length of position 3 is 113.05 mm. With -91.081 the image stays in place within 0.015 mm,
  the focal length is 113.67 mm (printed 113.66) and that of the second group -6.55 mm as printed,
  so -91.081 is used here.
