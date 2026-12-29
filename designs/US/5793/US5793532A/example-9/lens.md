# Zoom lens, 5 elements, 25 to 60 mm, f/4.65 to 8.07

- lens: US5793532A/example-9
- source: US5793532A
- example: Example 9, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25 to 60
- f_number: 4.65 to 8.07
- half_field_deg: 33.95 to 15.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 5 elements and 4
aspheric surfaces. The focal length is 25 to 60 mm at f/4.65 to 8.07, with a half field of 33.95 to
15.95 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d6 | d9 | d11 |
|---|---|---|---|---|---|---|---|
| 1 | 25 | 4.65 | 33.95 | 11.2884 | 0.6 | 15.4797 | 6.498547 |
| 2 | 38.7 | 6 | 24.25 | 9.1486 | 1.6529 | 10.5656 | 21.432737 |
| 3 | 60 | 8.07 | 15.95 | 2.9861 | 2.4909 | 9.9972 | 34.781629 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -203.6267 | 1.32 | 1.72916 / 54.68 | element 1 |
| 2 | 28.0638 | d2 | air | asphere |
| 3 | 11.8769 | 4.3 | 1.60342 / 38.01 | element 2 |
| 4 | -99.0234 | 0.279 | air |  |
| 5 | -63.7894 | 1.25 | 1.80518 / 25.43 | element 3, asphere |
| 6 | 14.5598 | d6 | air |  |
| 7 | 14.2753 | 3.5 | 1.53172 / 48.91 | element 4 |
| 8 | -13.8534 | 0.8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -9.9013 | 1.8 | 1.72916 / 54.68 | element 5, asphere |
| 11 | -31.0077 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 2.319E-05 | -9.116E-10 | 1.8546E-09 | -3.98E-12 |
| 5 | 0 | -1.4512E-04 | 9.3262E-07 | -5.1591E-08 | 1.1894E-09 |
| 8 | 0 | -1.3634E-05 | 7.0718E-07 | 1.5131E-08 | -4.3673E-11 |
| 10 | 0 | -2.1212E-05 | -2.8619E-06 | 7.471E-08 | -7.442E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25 | mm | 0.1 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 38.7 | mm | 0.155 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
