# Zoom lens, 5 elements, 3.8 to 10.9 mm, f/2.5 to 4.8

- lens: US7145732B2/example-6
- source: US7145732B2
- example: Example 6, tables 6, 10 and 11 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.8 to 10.9
- f_number: 2.5 to 4.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom optical system, imaging lens unit,
and digital apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 3.8 to 10.9
mm at f/2.5 to 4.8. The table gives 3 positions.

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

| position | focal length | F-number | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 3.8 | 2.5 | 8.334 | 0.5 | 2.139 | 0.6821094 |
| 2 | 7.5 | 4 | 3.773 | 6.7 | 0.5 | 0.6423769 |
| 3 | 10.9 | 4.8 | 0.504 | 9.469 | 0.999 | 0.6524967 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.645 | 0.8 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 4.117 | 1.443 | air | asphere |
| 3 | 6.24 | 2.659 | 1.5834 / 30.23 | element 2, asphere |
| 4 | 14.931 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 2.884 | 1.517 | 1.53048 / 55.72 | element 3, asphere |
| 7 | -3.126 | 0.5 | air | asphere |
| 8 | -2.106 | 1.465 | 1.5834 / 30.23 | element 4, asphere |
| 9 | 26.73 | d9 | air | asphere |
| 10 | 10.608 | 1.994 | 1.53048 / 55.72 | element 5, asphere |
| 11 | -8.902 | d11 | air | asphere |
| 12 | infinity | 1 | 1.5168 / 64.2 | plate |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.52E-03 | -3.98E-05 | -2.33E-07 | 2.09E-08 |
| 2 | 0 | -1.04E-03 | 1.78E-04 | -3.38E-06 | -6.21E-07 |
| 3 | 0 | -1.68E-03 | 1.27E-04 | 2.89E-06 | -8.36E-08 |
| 4 | 0 | -1.21E-03 | 8.39E-05 | 3.8E-06 | 3.72E-07 |
| 6 | 0 | -5.53E-03 | -7.16E-04 | 7.08E-05 | -5.77E-05 |
| 7 | 0 | 1.58E-02 | 7.34E-04 | -5.91E-04 | 5.24E-05 |
| 8 | 0 | 6.57E-02 | -4.43E-03 | -3.37E-04 | 3.15E-04 |
| 9 | 0 | 3.71E-02 | 2.23E-04 | -4.49E-04 | 1.11E-04 |
| 10 | 0 | -5.08E-04 | -2.19E-04 | 8.47E-05 | -3.17E-06 |
| 11 | 0 | 6.27E-04 | -9.35E-04 | 1.96E-04 | -6.45E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.8 | mm | 0.0152 | printed | Example 6, tables 6, 10 and 11 in text.md |
| f_2 | focal length | position 2 | 7.5 | mm | 0.03 | printed | Example 6, tables 6, 10 and 11 in text.md |
| f_3 | focal length | position 3 | 10.9 | mm | 0.0436 | printed | Example 6, tables 6, 10 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
