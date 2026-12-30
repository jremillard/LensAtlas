# Zoom lens, 10 elements, 18 to 56 mm, f/3.55 to 4.55

- lens: US9164259B2/example-1
- source: US9164259B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18 to 56
- f_number: 3.55 to 4.55
- half_field_deg: 38.27 to 14.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA, INC. from the patent "Zooming optical system, imaging optical device,
and digital device". It has 10 elements and 4 aspheric surfaces. The focal length is 18 to 56 mm at
f/3.55 to 4.55, with a half field of 38.27 to 14.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18 | 3.55 | 38.27 | 0.5 | 16.843 | 3.261 | 4.583 | 12 | 1.002852 |
| 2 | 31.75 | 4 | 24.096 | 8.676 | 6.938 | 4.366 | 3.478 | 20.215 | 1.004594 |
| 3 | 56 | 4.55 | 14.229 | 25.427 | 1.71 | 5.824 | 2.02 | 27.024 | 1.005354 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.92 | 2.2 | 1.84666 / 23.78 | element 1 |
| 2 | 31.86 | 5.859 | 1.72916 / 54.66 | element 2 |
| 3 | 128.093 | d3 | air |  |
| 4 | 70.71 | 1.2 | 1.834 / 37.35 | element 3 |
| 5 | 12.305 | 9.331 | air |  |
| 6 | -57.304 | 0.8 | 1.56732 / 42.85 | element 4 |
| 7 | 15.475 | 3.288 | 1.84666 / 23.78 | element 5 |
| 8 | 113.257 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 11.255 | 4.134 | 1.58313 / 59.38 | element 6, asphere |
| 11 | -41.229 | 0.998 | air | asphere |
| 12 | -76.032 | 1 | 1.70154 / 41.15 | element 7 |
| 13 | 7.695 | 7.744 | 1.497 / 81.61 | element 8 |
| 14 | -17.959 | d14 | air |  |
| 15 | -15.747 | 3.259 | 1.4971 / 81.56 | element 9, asphere |
| 16 | -11.32 | d16 | air | asphere |
| 17 | -17.404 | 1 | 1.72916 / 54.66 | element 10 |
| 18 | -181.898 | d18 | air |  |
| 19 | infinity | 3 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -1.91115E-05 | -4.46317E-07 | 9.77551E-09 |
| 11 | 0 | 7.87781E-05 | -3.42308E-07 | 8.79927E-09 |
| 15 | 0 | -2.0668E-04 | -1.67531E-06 | -2.34208E-08 |
| 16 | 0 | -8.32799E-05 | -7.41376E-07 | -1.02402E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18 | mm | 0.072 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.27 deg, position 1 | 12.916 | mm | 0.258 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 31.75 | mm | 0.127 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 56 | mm | 0.224 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
