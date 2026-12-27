# Zoom lens, 8 elements, 10.4 to 30 mm, f/2.06 to 4.9

- lens: US10539785B2/example-4
- source: US10539785B2
- example: Numerical Example 4, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.4 to 30
- f_number: 2.06 to 4.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup apparatus
including the same". It has 8 elements and 6 aspheric surfaces. The focal length is 10.4 to 30 mm at
f/2.06 to 4.9. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d5 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 10.4 | 2.06 | not given | 17.46 | 0 | 7.77 | 5.12 |
| 2 | 15.85 | 3.75 | not given | 6.72 | 2.63 | 14.97 | 3.85 |
| 3 | 30 | 4.9 | not given | 1.44 | -0.18 | 29.95 | 2.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -101.53 | 1 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 11.563 | 2.59 | air | asphere |
| 3 | 17.158 | 1.68 | 2.00272 / 19.3 | element 2 |
| 4 | 34.327 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 11.513 | 2.45 | 1.88202 / 37.2 | element 3, asphere |
| 7 | -158.863 | 0.2 | air | asphere |
| 8 | 12.241 | 2.1 | 1.883 / 40.8 | element 4 |
| 9 | -46.577 | 0.5 | 1.85478 / 24.8 | element 5 |
| 10 | 6.04 | 2.24 | air |  |
| 11 | -17.396 | 0.5 | 1.8061 / 33.3 | element 6 |
| 12 | 15.807 | 2.21 | 1.85135 / 40.1 | element 7 |
| 13 | -13.421 | 0.37 | air | asphere |
| 14 | infinity | d14 | air |  |
| 15 | 44.289 | 3.17 | 1.59201 / 67 | element 8 |
| 16 | -33.829 | d16 | air | asphere |
| 17 | infinity | 1.09 | 1.51633 / 64.1 |  |
| 18 | infinity | 1.61 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -4.65961E-05 | 8.0451E-07 | -5.60379E-09 | -1.8101E-11 | 2.63709E-13 |
| 2 | 0.132245 | -9.53359E-05 | -4.31947E-07 | 2.83384E-08 | -6.45846E-10 | 3.74432E-12 |
| 6 | 0 | -1.14474E-04 | -6.39836E-07 | -4.86347E-09 | -3.57225E-11 | 0 |
| 7 | 0 | -5.86274E-06 | 2.50952E-07 | -3.51576E-09 | 0 | 0 |
| 13 | 0 | -7.75182E-05 | 1.40589E-07 | -1.78341E-07 | 0 | 0 |
| 16 | 0 | 2.07327E-05 | -1.89462E-07 | 8.61167E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.4 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.45 | mm | 0.0298 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 15.85 | mm | 0.0634 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.18 | mm | 0.0247 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 30 | mm | 0.12 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.03 | mm | 0.0201 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_3`
  (calculated 5.00648). The patent means something else, or the number was misread.
