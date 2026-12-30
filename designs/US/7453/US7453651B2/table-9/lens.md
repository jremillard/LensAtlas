# Zoom lens, 6 elements, 6.62 to 18.9 mm, f/2.85 to 5.29

- lens: US7453651B2/table-9
- source: US7453651B2
- example: Table 9, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.62 to 18.9
- f_number: 2.85 to 5.29
- half_field_deg: 35.58 to 13.33
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 6 elements and 4 aspheric surfaces. The focal length is 6.62 to 18.9 mm at f/2.85 to 5.29, with
a half field of 35.58 to 13.33 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.62 | 2.85 | 35.58 | 15.57 | 9.36 | 1.2 | 0.508019 |
| 2 | 11.19 | 3.74 | 22.08 | 6.68 | 12.22 | 2.49 | 0.52209 |
| 3 | 18.9 | 5.29 | 13.33 | 1.64 | 15.13 | 6.5 | 0.538104 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.263 | 0.72 | 1.85049 / 40.21 | element 1, asphere |
| 2 | 5.304 | 2.89 | air | asphere |
| 3 | 11.037 | 1.33 | 1.92286 / 20.88 | element 2 |
| 4 | 22.921 | d4 | air |  |
| 5 | 6.056 | 1.97 | 1.58313 / 59.46 | element 3, asphere |
| 6 | -14.562 | 1.51 | air | asphere |
| 7 | -40.942 | 0.65 | 2.0816 / 30.38 | element 4 |
| 8 | 7.514 | 1.11 | air |  |
| 9 | 17.17 | 1.47 | 1.5168 / 64.2 | element 5 |
| 10 | -6.359 | d10 | air |  |
| 11 | -6.831 | 1.2 | 1.713 / 53.93 | element 6 |
| 12 | -8.857 | d12 | air |  |
| 13 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 14 | infinity | 0.64 | air |  |
| 15 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 4.21565E-04 | -3.66521E-05 | 1.77718E-06 | -4.17073E-08 | 3.60991E-10 |
| 2 | 0 | -1.36193E-04 | -3.26318E-05 | -1.51487E-06 | 1.60795E-07 | -5.28946E-09 |
| 5 | 0 | -3.76131E-04 | 1.04338E-06 | -1.32451E-06 | 1.15003E-07 | 0 |
| 6 | 0 | 7.93462E-04 | -2.04533E-05 | 1.23822E-06 | 2.56047E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.62 | mm | 0.0265 | printed | lens table of Table 9 in text.md |
| f_2 | focal length | position 2 | 11.19 | mm | 0.0448 | printed | lens table of Table 9 in text.md |
| f_3 | focal length | position 3 | 18.9 | mm | 0.0756 | printed | lens table of Table 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that the third lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 5, the front of that element.
