# Camera lens, 4 elements, 5.53 mm, f/2.88

- lens: US7012765B2/example-8
- source: US7012765B2
- example: Example 8, table 8 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.53
- f_number: 2.88
- half_field_deg: 31.75
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens and image pickup
device". It has 4 elements and 8 aspheric surfaces. The focal length is 5.53 mm at f/2.88, with a
half field of 31.75 degrees.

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
- Half field: 31.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.617 | 1.2 | 1.58913 / 61.2 | element 1, asphere |
| 2 | 11.119 | 0.18 | air | asphere |
| 3 | infinity | 0.66 | air | stop |
| 4 | -2.219 | 0.7 | 1.583 / 30 | element 2, asphere |
| 5 | -7.883 | 0.2 | air | asphere |
| 6 | -9.908 | 1.59 | 1.5318 / 56 | element 3, asphere |
| 7 | -1.337 | 0.1 | air | asphere |
| 8 | 6.225 | 0.88 | 1.5318 / 56 | element 4, asphere |
| 9 | 1.561 | 0.8 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.1 | plate |
| 11 | infinity | 0.2 | air |  |
| 12 | infinity | 0.3 | 1.51633 / 64.1 | plate |
| 13 | infinity | 0.9921203 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.16924 | 3.0054E-03 | 2.9171E-03 | -1.3621E-03 | 0 | 0 |
| 2 | 100 | -1.2464E-02 | -6.245E-03 | -8.6859E-03 | 0 | 0 |
| 4 | 3.1085 | 8.7226E-03 | -7.6214E-03 | 3.0388E-02 | 0 | 0 |
| 5 | 23.273 | 0 | 0 | 0 | 0 | 0 |
| 6 | 12.6 | 0 | 0 | 0 | 0 | 0 |
| 7 | -3.2935 | -3.7669E-02 | 8.7035E-03 | -1.1507E-03 | 2.0365E-04 | -9.6404E-06 |
| 8 | 0.43253 | -2.7834E-02 | 5.7856E-03 | -5.7795E-04 | 2.6377E-05 | -3.4301E-07 |
| 9 | -6.7677 | -2.2294E-02 | 2.6575E-03 | -2.0245E-04 | 9.4731E-06 | -1.7258E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.53 | mm | 0.0221 | printed | Example 8, table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not number the stop. It is surface 3 here, and surface 3 of the patent is surface
  4.
- The table was read by an AI from the text of the patent and traced before it was taken.
