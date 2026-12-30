# Zoom lens, 6 elements, 3.7 to 10.5 mm, f/2.6 to 4.8

- lens: US7145732B2/example-4
- source: US7145732B2
- example: Example 4, tables 4, 10 and 11 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.7 to 10.5
- f_number: 2.6 to 4.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom optical system, imaging lens unit,
and digital apparatus". It has 6 elements and 10 aspheric surfaces. The focal length is 3.7 to 10.5
mm at f/2.6 to 4.8. The table gives 3 positions.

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

| position | focal length | F-number | d4 | d11 | d15 |
|---|---|---|---|---|---|
| 1 | 3.7 | 2.6 | 6.822 | 0.5 | 0.6909671 |
| 2 | 7.2 | 3.7 | 2.03 | 3.806 | 0.6669601 |
| 3 | 10.5 | 4.8 | 0.5 | 6.822 | 0.642051 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.804 | 0.8 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 3.657 | 1.588 | air | asphere |
| 3 | 4.559 | 1.454 | 1.5834 / 30.23 | element 2, asphere |
| 4 | 5.233 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 4.408 | 1.092 | 1.53048 / 55.72 | element 3, asphere |
| 7 | -17.312 | 0.3 | air | asphere |
| 8 | 4.493 | 1.307 | 1.53048 / 55.72 | element 4 |
| 9 | -5.007 | 0.5 | air |  |
| 10 | -2.315 | 0.8 | 1.5834 / 30.23 | element 5, asphere |
| 11 | 11.068 | d11 | air | asphere |
| 12 | 6.801 | 1.687 | 1.53048 / 55.72 | element 6, asphere |
| 13 | -67.629 | 0.5 | air | asphere |
| 14 | infinity | 2 | 1.5168 / 64.2 | plate |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.75E-03 | -8.62E-05 | -1.38E-06 | 7.7E-08 |
| 2 | 0 | 2.79E-04 | 5.43E-04 | 1.71E-05 | -4.39E-06 |
| 3 | 0 | -5.89E-03 | 5.32E-04 | -1.28E-05 | -1.01E-06 |
| 4 | 0 | -6.33E-03 | 3.55E-04 | 5.45E-07 | -1.36E-06 |
| 6 | 0 | -6.16E-03 | -1.06E-03 | -1.71E-04 | -2.27E-05 |
| 7 | 0 | -6.05E-03 | -7.74E-04 | -1.58E-04 | 8.26E-06 |
| 10 | 0 | 4.69E-02 | -1.01E-02 | 2.48E-03 | -1.25E-04 |
| 11 | 0 | 4.68E-02 | -6.73E-03 | 1.3E-03 | 1.03E-04 |
| 12 | 0 | 1.73E-03 | 1.34E-04 | 6.64E-06 | -1.93E-06 |
| 13 | 0 | 3.72E-03 | -3.63E-04 | 8.98E-05 | -8.84E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.7 | mm | 0.0148 | printed | Example 4, tables 4, 10 and 11 in text.md |
| f_2 | focal length | position 2 | 7.2 | mm | 0.0288 | printed | Example 4, tables 4, 10 and 11 in text.md |
| f_3 | focal length | position 3 | 10.5 | mm | 0.042 | printed | Example 4, tables 4, 10 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths are printed with one decimal only. The table gives 3.66, 7.22, 10.49 mm, which
  is the same after rounding.
- The table was read by an AI from the text of the patent and traced before it was taken.
