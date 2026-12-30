# Zoom lens, 11 elements, 9.7 to 53.4 mm, f/1.8

- lens: US5048939A/example-2
- source: US5048939A
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.7 to 53.4
- f_number: 1.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hitachi, Ltd. from the patent "Zoom lens system". It has 11 elements and one aspheric
surface. The focal length is 9.7 to 53.4 mm at f/1.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 9.7 | 1.8 | not given | 0.71 | 13.99 | 5.62 | 4.364785 |
| 2 | 34.2 | 1.8 | not given | 13.9 | 1.6 | 4.82 | 4.370936 |
| 3 | 53.4 | 1.8 | not given | 16.58 | 2.74 | 1 | 4.37153 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.03 | 0.9 | 1.8467 / 23.9 | element 1 |
| 2 | 27.47 | 4.78 | 1.5891 / 61.3 | element 2 |
| 3 | -91 | 0.2 | air |  |
| 4 | 21.96 | 2.77 | 1.5891 / 61.3 | element 3 |
| 5 | 49.92 | d5 | air |  |
| 6 | 20.98 | 0.85 | 1.7432 / 49.3 | element 4 |
| 7 | 9.007 | 2.78 | air |  |
| 8 | -13.96 | 0.85 | 1.7432 / 49.3 | element 5 |
| 9 | 10.34 | 2.32 | 1.8467 / 23.9 | element 6 |
| 10 | 305.8 | d10 | air |  |
| 11 | -16.04 | 0.85 | 1.7215 / 29.2 | element 7 |
| 12 | -75.46 | d12 | air |  |
| 13 | 13.79 | 3.03 | 1.5891 / 61.3 | element 8, asphere |
| 14 | -79.06 | 0.8 | air |  |
| 15 | infinity | 1.8 | air | stop |
| 16 | 13.47 | 3.68 | 1.5891 / 61.3 | element 9 |
| 17 | -34.56 | 0.2 | air |  |
| 18 | 11.67 | 0.85 | 1.8467 / 23.9 | element 10 |
| 19 | 6.53 | 1 | air |  |
| 20 | 11.54 | 2.5 | 1.5407 / 47.2 | element 11 |
| 21 | 28.46 | 8 | air |  |
| 22 | infinity | 5.5 | 1.5163 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -1.159 | -1.276E-04 | 6.312E-07 | -1.817E-08 | 1.147E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.7 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 34.2 | mm | 0.137 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.