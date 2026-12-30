# Miniature camera lens, 2 elements, 2.79 mm, f/2.88

- lens: US8274745B2/example-9
- source: US8274745B2
- example: Example 9, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.79
- f_number: 2.88
- half_field_deg: 31.61
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup device, and mobile terminal device". It has 2 elements and 4 aspheric surfaces. The focal
length is 2.79 mm at f/2.88, with a half field of 31.61 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.612 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | infinity | -0.152 | air |  |
| 3 | 0.831 | 0.655 | 1.56907 / 71.3 | element 1, asphere |
| 4 | 1.649 | 0.451 | air | asphere |
| 5 | -4.282 | 1.3 | 1.7308 / 40.5 | element 2, asphere |
| 6 | -22.684 | 0.27 | air | asphere |
| 7 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 8 | infinity | 0.107 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -8.46323 | 1.75375E+00 | -5.77888E+00 | 1.91088E+01 | -3.5115E+01 | 2.84005E+01 | 0 | 0 |
| 4 | -2.38385 | 4.04772E-01 | -4.65692E-01 | 1.03352E+01 | -3.93884E+01 | 7.95965E+01 | 1.53489E+02 | -3.21233E+02 |
| 5 | 2.51547 | -3.99652E-01 | 9.00698E-01 | -6.95404E+00 | 1.85273E+01 | -2.42563E+01 | 0 | 0 |
| 6 | 30 | -5.60431E-02 | 1.18903E-02 | -4.65382E-02 | 2.92407E-02 | -7.10419E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.0112 | printed | lens table of Example 9 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.706 | mm | 0.006 | printed | lens table of Example 9 in text.md |
| ih | image height of the chief ray, magnitude | 31.612 deg | 1.75 | mm | 0.035 | printed | lens table of Example 9 in text.md |
| f_e1 | focal length of surfaces 3 to 4 |  | 2.281 | mm | 0.00912 | printed | table 9 in text.md |
| f_e2 | focal length of surfaces 5 to 6 |  | -7.444 | mm | 0.0298 | printed | table 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
