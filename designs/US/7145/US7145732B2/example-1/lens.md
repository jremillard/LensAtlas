# Zoom lens, 5 elements, 4.1 to 11.8 mm, f/2.7 to 4.8

- lens: US7145732B2/example-1
- source: US7145732B2
- example: Example 1, tables 1, 10 and 11 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.1 to 11.8
- f_number: 2.7 to 4.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom optical system, imaging lens unit,
and digital apparatus". It has 5 elements and 7 aspheric surfaces. The focal length is 4.1 to 11.8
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
| 1 | 4.1 | 2.7 | 10.71 | 1.677 | 1.214773 |
| 2 | 8.1 | 3.8 | 2.974 | 5.691 | 1.188346 |
| 3 | 11.8 | 4.8 | 0.5 | 9.343 | 1.173687 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.428 | 0.8 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 4.604 | 1.341 | air | asphere |
| 3 | 6.72 | 1.818 | 1.5834 / 30.23 | element 2 |
| 4 | 14.31 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 2.765 | 1.499 | 1.53048 / 55.72 | element 3 |
| 7 | -5.275 | 0.5 | air | asphere |
| 8 | -2.838 | 0.998 | 1.5834 / 30.23 | element 4, asphere |
| 9 | 36.048 | d9 | air | asphere |
| 10 | 9.723 | 1.616 | 1.53048 / 55.72 | element 5, asphere |
| 11 | -27.313 | 1.895 | air | asphere |
| 12 | infinity | 1 | 1.5168 / 64.2 | plate |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.23E-04 | -5.02E-06 | 6.61E-08 | 7.46E-10 |
| 2 | 0 | -3.92E-04 | 5.86E-05 | -4.11E-06 | 9.23E-08 |
| 7 | 0 | 7.11E-03 | 2.01E-04 | -2.94E-04 | 3.24E-05 |
| 8 | 0 | 2.8E-02 | -3.15E-03 | 2.27E-05 | 1.84E-05 |
| 9 | 0 | 2.56E-02 | -7.98E-04 | 3.76E-04 | 3.43E-05 |
| 10 | 0 | 1.98E-03 | -7.44E-05 | 4.54E-05 | -1.19E-06 |
| 11 | 0 | 4.13E-03 | -3.55E-04 | 6.8E-05 | 1.09E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.1 | mm | 0.0164 | printed | Example 1, tables 1, 10 and 11 in text.md |
| f_2 | focal length | position 2 | 8.1 | mm | 0.0324 | printed | Example 1, tables 1, 10 and 11 in text.md |
| f_3 | focal length | position 3 | 11.8 | mm | 0.0472 | printed | Example 1, tables 1, 10 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
