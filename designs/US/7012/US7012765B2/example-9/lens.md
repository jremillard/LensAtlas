# Camera lens, 4 elements, 4.66 mm, f/3.6

- lens: US7012765B2/example-9
- source: US7012765B2
- example: Example 9, table 9 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.66
- f_number: 3.6
- half_field_deg: 31.65
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens and image pickup
device". It has 4 elements and 8 aspheric surfaces. The focal length is 4.66 mm at f/3.6, with a
half field of 31.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.552 | 1 | 1.58913 / 61.2 | element 1, asphere |
| 2 | 18.403 | 0.27 | air | asphere |
| 3 | infinity | 0.53 | air | stop |
| 4 | -2.445 | 0.7 | 1.583 / 30 | element 2, asphere |
| 5 | -10.293 | 0.12 | air | asphere |
| 6 | -6.143 | 1.4 | 1.5318 / 56 | element 3, asphere |
| 7 | -1.162 | 0.1 | air | asphere |
| 8 | 4.026 | 0.83 | 1.583 / 30 | element 4, asphere |
| 9 | 1.237 | 0.8 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.1 | plate |
| 11 | infinity | 0.7547628 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.42352 | 1.4799E-03 | 2.9845E-03 | -3.7511E-03 | 0 | 0 |
| 2 | -8.7426 | -1.1864E-02 | -2.0725E-02 | 9.042E-03 | 0 | 0 |
| 4 | 5.3912 | -8.5329E-03 | -3.7468E-02 | 7.7046E-02 | 0 | 0 |
| 5 | 50 | 0 | 0 | 0 | 0 | 0 |
| 6 | -32.84 | 0 | 0 | 0 | 0 | 0 |
| 7 | -2.9748 | -6.9995E-02 | 2.3489E-02 | -4.8834E-03 | 2.4773E-05 | 1.9653E-04 |
| 8 | -18.687 | -4.085E-02 | 1.3255E-02 | -2.2647E-03 | 1.4861E-04 | -2.7003E-06 |
| 9 | -5.4074 | -3.7739E-02 | 8.1004E-03 | -1.147E-03 | 7.0957E-05 | -1.7831E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.66 | mm | 0.0186 | printed | Example 9, table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not number the stop. It is surface 3 here, and surface 3 of the patent is surface
  4.
- The table was read by an AI from the text of the patent and traced before it was taken.
