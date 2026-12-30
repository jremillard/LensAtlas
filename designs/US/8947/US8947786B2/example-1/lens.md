# Zoom lens, 10 elements, 4.01 to 15.26 mm, f/1.55 to 3.60

- lens: US8947786B2/example-1
- source: US8947786B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.01 to 15.26
- f_number: 1.55 to 3.60
- half_field_deg: 65.205 to 16.625
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 10 elements and 2 aspheric surfaces. The focal length is 4.01 to 15.26 mm
at f/1.55 to 3.60, with a half field of 65.205 to 16.625 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d11 | d19 |
|---|---|---|---|---|---|---|
| 1 | 4.01 | 1.55 | 65.205 | 21.04 | 16.36 | 5 |
| 2 | 9.64 | 2.20 | 26.305 | 2.17 | 8.53 | 12.83 |
| 3 | 15.26 | 3.60 | 16.625 | 2.97 | 0.69 | 20.67 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.3719 | 2.31 | 1.7859 / 44.2 | element 1 |
| 2 | 12.7413 | 4.36 | air |  |
| 3 | 46.1746 | 0.99 | 1.90366 / 31.3 | element 2 |
| 4 | 12.2077 | 5.26 | air |  |
| 5 | -24.5543 | 0.96 | 1.603 / 65.4 | element 3 |
| 6 | infinity | 0.1 | air |  |
| 7 | 32.0979 | 3.6 | 1.84666 / 23.8 | element 4 |
| 8 | -32.0979 | 0.33 | air |  |
| 9 | -25.5735 | 0.9 | 1.717 / 47.9 | element 5 |
| 10 | -122.1715 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 12.3113 | 3.9 | 1.56865 / 58.3 | element 6, asphere |
| 13 | 540.2259 | 0.15 | air | asphere |
| 14 | 30.5183 | 0.8 | 1.72916 / 54.7 | element 7 |
| 15 | 14.352 | 5.44 | 1.497 / 81.5 | element 8 |
| 16 | -14.352 | 0.1 | air |  |
| 17 | 41.1003 | 1.14 | 1.801 / 35 | element 9 |
| 18 | 7.09 | 6.1 | 1.497 / 81.5 | element 10 |
| 19 | infinity | d19 | air |  |
| 20 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 21 | infinity | 5.03 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 12 | 1.42133 | 7.71911E-05 | -1.79255E-04 | 1.15076E-05 | -1.56358E-06 | -6.04602E-07 | 2.4218E-08 | 2.77702E-08 |
| 13 | -271620 | 9.53577E-05 | 3.2517E-04 | -1.01143E-04 | 2.36074E-05 | -1.55662E-06 | -2.02458E-07 | -5.52251E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 12 | -4.09355E-09 | -3.59925E-10 | -1.87049E-11 | 1.99772E-11 | 6.51423E-13 | -1.61898E-13 | -4.39565E-14 |
| 13 | 5.68892E-09 | 5.71788E-10 | -1.23435E-10 | 4.09587E-12 | -2.64642E-12 | 1.00535E-13 | 3.79871E-14 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 12 | -2.61944E-15 | 4.02202E-16 | 2.08253E-16 | -2.00705E-17 |
| 13 | 2.42922E-15 | -2.06388E-16 | -1.01262E-16 | 7.63321E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.01 | mm | 0.016 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 9.64 | mm | 0.0386 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 15.26 | mm | 0.061 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
