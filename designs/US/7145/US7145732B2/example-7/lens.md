# Zoom lens, 5 elements, 3.6 to 10.2 mm, f/3 to 4.8

- lens: US7145732B2/example-7
- source: US7145732B2
- example: Example 7, tables 7, 10 and 11 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.6 to 10.2
- f_number: 3 to 4.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom optical system, imaging lens unit,
and digital apparatus". It has 5 elements and 8 aspheric surfaces. The focal length is 3.6 to 10.2
mm at f/3 to 4.8. The table gives 3 positions.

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
| 1 | 3.6 | 3 | 13.523 | 0.189 | 0.810723 |
| 2 | 7 | 3.9 | 3.345 | 3.104 | 0.8121379 |
| 3 | 10.2 | 4.8 | 0.1 | 5.781 | 0.8106324 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.958 | 2.028 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 6.919 | 1.113 | air | asphere |
| 3 | 5.459 | 2.651 | 1.5834 / 30.23 | element 2, asphere |
| 4 | 7.046 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 2.773 | 1.439 | 1.53048 / 55.72 | element 3 |
| 7 | -5.059 | 0.5 | air | asphere |
| 8 | -2.31 | 1.306 | 1.5834 / 30.23 | element 4, asphere |
| 9 | -15.521 | d9 | air | asphere |
| 10 | 6.186 | 3.495 | 1.53048 / 55.72 | element 5, asphere |
| 11 | 32.775 | 0.882 | air | asphere |
| 12 | infinity | 1 | 1.5168 / 64.2 | plate |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.38E-03 | -7.71E-05 | 1.18E-06 | -7.31E-09 |
| 2 | 0 | 5.73E-03 | 2.1E-05 | -9.98E-06 | 1.76E-07 |
| 3 | 0 | 2.21E-03 | -9E-05 | 1.9E-06 | -6.81E-08 |
| 7 | 0 | 8.64E-03 | 2.59E-05 | -1.21E-03 | 4.07E-04 |
| 8 | 0 | 4.11E-02 | -4.62E-03 | -5.37E-04 | 4.75E-04 |
| 9 | 0 | 2.78E-02 | -8.52E-04 | 1.57E-04 | 6.11E-05 |
| 10 | 0 | 1.86E-03 | 1.51E-04 | -2.55E-06 | 1.49E-08 |
| 11 | 0 | 9.02E-03 | -2.63E-03 | 6.35E-04 | -3.99E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.6 | mm | 0.0144 | printed | Example 7, tables 7, 10 and 11 in text.md |
| f_2 | focal length | position 2 | 7 | mm | 0.028 | printed | Example 7, tables 7, 10 and 11 in text.md |
| f_3 | focal length | position 3 | 10.2 | mm | 0.0408 | printed | Example 7, tables 7, 10 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths are printed with one decimal only. The table gives 3.55, 7.03, 10.21 mm, which
  is the same after rounding.
- The table was read by an AI from the text of the patent and traced before it was taken.
