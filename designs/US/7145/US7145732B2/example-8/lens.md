# Zoom lens, 5 elements, 3.9 to 11.3 mm, f/2.7 to 4.8

- lens: US7145732B2/example-8
- source: US7145732B2
- example: Example 8, tables 8, 10 and 11 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.9 to 11.3
- f_number: 2.7 to 4.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom optical system, imaging lens unit,
and digital apparatus". It has 5 elements and 7 aspheric surfaces. The focal length is 3.9 to 11.3
mm at f/2.7 to 4.8. The table gives 3 positions.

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
| 1 | 3.9 | 2.7 | 10.73 | 1.055 | 1.463424 |
| 2 | 7.8 | 3.8 | 3.236 | 5.419 | 1.410193 |
| 3 | 11.3 | 4.8 | 0.8 | 9.321 | 1.419576 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.108 | 0.8 | 1.493 / 58.34 | element 1, asphere |
| 2 | 4.631 | 1.401 | air | asphere |
| 3 | 7.014 | 1.835 | 1.5834 / 30.23 | element 2 |
| 4 | 14.74 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 2.572 | 1.65 | 1.493 / 58.34 | element 3 |
| 7 | -5.153 | 0.5 | air | asphere |
| 8 | -2.738 | 1.053 | 1.5834 / 30.23 | element 4, asphere |
| 9 | 61.133 | d9 | air | asphere |
| 10 | 25.149 | 1.451 | 1.53048 / 55.72 | element 5, asphere |
| 11 | -8.15 | 2.137 | air | asphere |
| 12 | infinity | 1 | 1.5168 / 64.2 | plate |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.7E-04 | -4.19E-06 | -1.93E-07 | 6.86E-09 |
| 2 | 0 | -7.45E-04 | 6.56E-05 | -4.85E-06 | 7.14E-08 |
| 7 | 0 | 1.01E-02 | -3.58E-04 | -4.88E-04 | 6.3E-05 |
| 8 | 0 | 2.94E-02 | -4.66E-03 | -1.64E-04 | 8.16E-05 |
| 9 | 0 | 2.51E-02 | -1.03E-03 | 1.76E-04 | 1.25E-04 |
| 10 | 0 | 1.89E-03 | -1.93E-04 | 4.16E-05 | -6.31E-07 |
| 11 | 0 | 3.71E-03 | -3.79E-04 | 4.33E-05 | 7.54E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.9 | mm | 0.0156 | printed | Example 8, tables 8, 10 and 11 in text.md |
| f_2 | focal length | position 2 | 7.8 | mm | 0.0312 | printed | Example 8, tables 8, 10 and 11 in text.md |
| f_3 | focal length | position 3 | 11.3 | mm | 0.0452 | printed | Example 8, tables 8, 10 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths are printed with one decimal only. The table gives 3.93, 7.77, 11.30 mm, which
  is the same after rounding.
- The table was read by an AI from the text of the patent and traced before it was taken.
