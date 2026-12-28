# Wide-angle lens, 4 elements, 1.05 mm, f/2.12

- lens: US11237362B2/embodiment-2
- source: US11237362B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.05
- f_number: 2.12
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 1.05 mm at f/2.12, with a half field of 47.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.523 | 0.294 | 1.544 / 56 | element 1, asphere |
| 2 | 1.039 | 0.201 | air | asphere |
| 3 | infinity | 0.147 | air | stop |
| 4 | -1.516 | 0.542 | 1.55 / 53 | element 2, asphere |
| 5 | -1.855 | -0.012 | air | asphere |
| 6 | infinity | 0.118 | air |  |
| 7 | 0.734 | 1.183 | 1.544 / 56 | element 3, asphere |
| 8 | -0.432 | 0.076 | air | asphere |
| 9 | -0.283 | 0.25 | 1.686 / 18.4 | element 4, asphere |
| 10 | -0.556 | 0.43 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.449 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -99 | 1.5453E+00 | -6.4838E+00 | 4.9635E+01 | -3.4513E+02 | 1.7558E+03 | -5.9046E+03 | 1.2338E+04 |
| 2 | 0 | 3.455E+00 | -5.4939E+01 | 3.1992E+03 | -1.0104E+05 | 1.8786E+06 | -2.0746E+07 | 1.3339E+08 |
| 4 | 0 | 6.8345E-02 | 1.5537E+01 | -6.2151E+02 | 1.6921E+04 | -2.851E+05 | 3.0024E+06 | -1.9252E+07 |
| 5 | 0 | -2.5986E+00 | 1.7034E+01 | -1.1548E+02 | 6.558E+02 | -3.0472E+03 | 1.0901E+04 | -2.6827E+04 |
| 7 | -9.7192 | 4.7729E-01 | -2.091E+00 | 1.0218E+01 | -3.7599E+01 | 9.1515E+01 | -1.3933E+02 | 1.2706E+02 |
| 8 | -4.114 | -6.3383E-01 | 2.3988E+00 | -1.4979E+01 | 7.3121E+01 | -2.1516E+02 | 3.7948E+02 | -3.8815E+02 |
| 9 | -2.5207 | 1.4811E-01 | 1.0331E+00 | -7.2017E+00 | 3.6207E+01 | -1.2578E+02 | 2.7166E+02 | -3.4121E+02 |
| 10 | -1.1411 | 2.2202E+00 | -6.2857E+00 | 2.2989E+01 | -6.3502E+01 | 1.1651E+02 | -1.3646E+02 | 9.5037E+01 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.4411E+04 | 7.1588E+03 |
| 2 | -4.5518E+08 | 6.2896E+08 |
| 4 | 6.8572E+07 | -1.0408E+08 |
| 5 | 3.8979E+04 | -2.5032E+04 |
| 7 | -6.2966E+01 | 1.2764E+01 |
| 8 | 2.0981E+02 | -4.5954E+01 |
| 9 | 2.2682E+02 | -6.1648E+01 |
| 10 | -3.3967E+01 | 4.2355E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.05 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.86 | mm | 0.0149 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -34.84 | mm | 0.279 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.78 | mm | 0.00624 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.34 | mm | 0.0107 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
