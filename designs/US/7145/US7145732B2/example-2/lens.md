# Zoom lens, 5 elements, 5.3 to 13.3 mm, f/3.4 to 5.7

- lens: US7145732B2/example-2
- source: US7145732B2
- example: Example 2, tables 2, 10 and 11 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.3 to 13.3
- f_number: 3.4 to 5.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom optical system, imaging lens unit,
and digital apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 5.3 to 13.3
mm at f/3.4 to 5.7. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 5.3 | 3.4 | 7.315 | 1.3 | 0.5258152 |
| 2 | 8.5 | 4.3 | 3.051 | 4.447 | 0.5000647 |
| 3 | 13.3 | 5.7 | 0.5 | 9.206 | 0.416754 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -37.132 | 0.8 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 3.958 | 1.051 | air | asphere |
| 3 | 5.333 | 1.799 | 1.5834 / 30.23 | element 2, asphere |
| 4 | 10.041 | d4 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 4.005 | 2.122 | 1.53048 / 55.72 | element 3, asphere |
| 7 | -3.023 | 0.1 | air | asphere |
| 8 | -5.949 | 1.61 | 1.5834 / 30.23 | element 4, asphere |
| 9 | 5.002 | d9 | air | asphere |
| 10 | 5.914 | 2.955 | 1.53048 / 55.72 | element 5, asphere |
| 11 | 7.328 | 2.758 | air | asphere |
| 12 | infinity | 0.5 | 1.5168 / 64.2 | plate |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.65E-03 | -1.29E-04 | -2.61E-08 | 5.96E-08 | 5.49E-10 |
| 2 | 0 | 5.3E-04 | 4.94E-04 | 6.15E-06 | -8.2E-06 | 3.51E-07 |
| 3 | 0 | -3.22E-03 | 6.65E-04 | -7.59E-05 | 4.56E-06 | -9.04E-08 |
| 4 | 0 | -2.22E-03 | 1.62E-04 | -3.29E-05 | 4E-06 | -8.53E-08 |
| 6 | 0 | -4.2E-03 | -8.38E-04 | 4.93E-05 | -7.82E-05 | 3.13E-06 |
| 7 | 0 | 9.73E-03 | 1.03E-03 | -1.5E-03 | 3.55E-04 | -2.9E-05 |
| 8 | 0 | 2.84E-03 | 3.25E-03 | -2.08E-03 | 4.92E-04 | -3.47E-05 |
| 9 | 0 | -1.56E-04 | 2.14E-03 | -4.62E-04 | 7.05E-05 | -2.23E-06 |
| 10 | 0 | 8.84E-04 | 2.71E-06 | 2.88E-06 | -3.71E-07 | 1.77E-08 |
| 11 | 0 | 4.14E-03 | -4.93E-04 | 1.37E-04 | -1.5E-05 | 6.63E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.3 | mm | 0.0212 | printed | Example 2, tables 2, 10 and 11 in text.md |
| f_2 | focal length | position 2 | 8.5 | mm | 0.034 | printed | Example 2, tables 2, 10 and 11 in text.md |
| f_3 | focal length | position 3 | 13.3 | mm | 0.0532 | printed | Example 2, tables 2, 10 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths are printed with one decimal only. The table gives 5.33, 8.51, 13.28 mm, which
  is the same after rounding.
- The table was read by an AI from the text of the patent and traced before it was taken.
