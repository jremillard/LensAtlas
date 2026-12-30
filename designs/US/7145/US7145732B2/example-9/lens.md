# Zoom lens, 5 elements, 4 to 11.4 mm, f/2.7 to 4.8

- lens: US7145732B2/example-9
- source: US7145732B2
- example: Example 9, tables 9, 10 and 11 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4 to 11.4
- f_number: 2.7 to 4.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom optical system, imaging lens unit,
and digital apparatus". It has 5 elements and 7 aspheric surfaces. The focal length is 4 to 11.4 mm
at f/2.7 to 4.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 4 | 2.7 | 10.51 | 1.502 | 0.8911509 |
| 2 | 7.9 | 3.7 | 3.153 | 5.636 | 0.8580726 |
| 3 | 11.4 | 4.8 | 0.8 | 9.396 | 0.8348872 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.846 | 0.8 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 4.476 | 1.293 | air | asphere |
| 3 | 6.361 | 1.815 | 1.5834 / 30.23 | element 2 |
| 4 | 12.521 | d4 | air |  |
| 5 | 2.777 | 1.519 | 1.53048 / 55.72 | element 3 |
| 6 | -5.287 | 0.5 | air | asphere |
| 7 | -2.707 | 0.996 | 1.5834 / 30.23 | element 4, asphere |
| 8 | 652.864 | 0 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 7.766 | 2.67 | 1.53048 / 55.72 | element 5, asphere |
| 11 | -130.729 | 1.571 | air | asphere |
| 12 | infinity | 1 | 1.5168 / 64.2 | plate |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.06E-04 | -4.34E-06 | -3.11E-08 | 3.14E-09 |
| 2 | 0 | -3.03E-04 | 1.46E-05 | -2.13E-07 | -5.75E-08 |
| 6 | 0 | 7.5E-03 | -1.09E-04 | -1.61E-04 | 2.02E-05 |
| 7 | 0 | 3.24E-02 | -3.6E-03 | 2.38E-05 | 6.98E-05 |
| 8 | 0 | 2.75E-02 | -2.86E-04 | -2.23E-04 | 2.01E-04 |
| 10 | 0 | 1.58E-03 | -5.13E-05 | 2.62E-05 | -8.92E-07 |
| 11 | 0 | 4.53E-03 | -3.69E-04 | 5.14E-05 | 2.46E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4 | mm | 0.016 | printed | Example 9, tables 9, 10 and 11 in text.md |
| f_2 | focal length | position 2 | 7.9 | mm | 0.0316 | printed | Example 9, tables 9, 10 and 11 in text.md |
| f_3 | focal length | position 3 | 11.4 | mm | 0.0456 | printed | Example 9, tables 9, 10 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the glasses of the second lens group one row too low (beside surfaces 6 and 8).
  They belong to surfaces 5 and 7, as in the other examples; only then do the focal lengths agree.
- The focal lengths are printed with one decimal only. The table gives 3.97, 7.86, 11.42 mm, which
  is the same after rounding.
- The table was read by an AI from the text of the patent and traced before it was taken.
