# Zoom lens, 6 elements, 3.71 to 10.56 mm, f/2.87 to 5.85

- lens: US7986467B2/table-26
- source: US7986467B2
- example: Table 26, TABLE-US-00026 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.71 to 10.56
- f_number: 2.87 to 5.85
- half_field_deg: 32.4 to 11.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 6 elements
and 7 aspheric surfaces. The focal length is 3.71 to 10.56 mm at f/2.87 to 5.85, with a half field
of 32.4 to 11.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9. The patent says that the rim of this lens on the object side is the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 3.71 | 2.87 | 32.4 | 1.1 | 7.37 | 1.8 | 1.9 |
| 2 | 6.26 | 4.1 | 19.25 | 2.01 | 3.56 | 5.29 | 1.3 |
| 3 | 10.56 | 5.85 | 11.65 | 1.1 | 0.6 | 9.47 | 1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.972 | 0.6 | 1.834 / 37.3 | element 1 |
| 2 | 10.299 | 1.02 | air |  |
| 3 | infinity | 5.8 | 1.834 / 37.3 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 10.513 | 1.26 | 1.583 / 30 | element 2, asphere |
| 6 | -43.696 | d6 | air | asphere |
| 7 | 12.985 | 0.5 | 1.53 / 55.8 | element 3, asphere |
| 8 | 5.577 | d8 | air |  |
| 9 | 2.797 | 1.76 | 1.694 / 53.2 | element 4, asphere, stop |
| 10 | -4.325 | 0.2 | air | asphere |
| 11 | -16.473 | 1.4 | 2.082 / 30.1 | element 5 |
| 12 | 2.684 | d12 | air | asphere |
| 13 | -118.303 | 1.69 | 1.53 / 55.8 | element 6 |
| 14 | -3.45 | d14 | air | asphere |
| 15 | infinity | 0.5 | 1.517 / 64.2 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -7.921E-04 | -4.164E-05 | 8.401E-06 | 0 |
| 6 | 0 | -3.607E-04 | -1.05E-04 | 2.26E-05 | -6.997E-07 |
| 7 | 0 | 1.597E-03 | -2.319E-04 | 5.337E-05 | -3.922E-06 |
| 9 | 0 | -2.935E-03 | -3.24E-04 | 1.419E-06 | -7.652E-05 |
| 10 | 0 | 1.661E-02 | -3.115E-03 | -2.867E-05 | 0 |
| 12 | 0 | -5.934E-03 | 2.337E-03 | 4.133E-03 | -1.409E-03 |
| 14 | 0 | 9.945E-03 | -5.724E-04 | 4.373E-05 | 5.696E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.71 | mm | 0.0148 | printed | TABLE-US-00026 or the text next to it |
| f_2 | focal length | position 2 | 6.26 | mm | 0.025 | printed | TABLE-US-00026 or the text next to it |
| f_3 | focal length | position 3 | 10.56 | mm | 0.0422 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
